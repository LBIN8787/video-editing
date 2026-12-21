"""Validate the planned beats against rendered scene IDs and timecodes before review."""
import hashlib
import json
import math
import re
from market_summary import cpu_end
import subprocess
from fractions import Fraction

MAP="02_script/market_structure.json"
GUIDE="""
문서형 primary 단독 논점은 시연과 구분한다. 문서의 영문 원문·한국어·발행처와 공시 위치를 모두 기록하고 proof.claim의 실제 원문 구절과 proof.locator에 대응하는 document 장면을 최종 디자인에서 확인한다. demo와 inside는 문서로 갈음할 수 없다.
렌더 전에 02_script/market_structure.json에 {"video":구성 단계의 video 원문 객체,"scene_ids":[[1,2],[3,4]]} 형식으로 실제 편집표를 쓴다. scene_ids는 원래 beats 순서대로 검증에 사용한 hybrid.json 장면 ID를 한 묶음씩 기록한다. 하나의 장면은 여러 논점에 쓰일 수 있다. style-interview는 실제 bite로, style-documentary·style-cutaway는 실제 시연·단면 장면에 visual_style로 같은 값을 기록한다. 텍스트 표를 단면이나 시연으로 대체 표기할 수 없다. 장 전환은 해당 원본을 배경으로 하고 마지막은 결론과 관계를 요약한 outro다. outro는 현재 CPU 회색 요약이 기본이다. 장면 자체에 summary 배열 예시 [ {"at":0,"claim":"확인한 변화","nodes":[["도입","증가"],["업무량","증가"],["필요 용량","확대 가능"]],"limit":"여유 설비가 있으면 주문 시점은 달라진다"} ] 형식으로 실제 주제에 맞는 요약을 넣는다. at은 해당 장면 안의 초, 첫 값은 0. 각 배열은 원고에 맞춰 5~24초마다 교체한다. 전각 기준 title 22자, claim 30자, nodes 3쌍의 각 줄 9자, limit 34자 이내다. 검수자는 장면 번호와 재생 시점으로 대응과 한계를 직접 확인한다.
"""
def get(root,key):
    p=root/key
    if p.resolve()!=root.resolve()/key or not p.is_file():
        raise RuntimeError("실제 장면 근거 누락 "+key)
    return p.read_text("utf-8-sig")

def media(path):
    data=json.loads(subprocess.run(["ffprobe","-v","error","-show_entries","stream=codec_type,avg_frame_rate,duration","-of","json",str(path)],capture_output=True,text=True,timeout=30,check=True).stdout)
    return {s["codec_type"]:s for s in data["streams"]}

def seconds(value):
    h,m,s=value.split(":")
    return int(h)*3600+int(m)*60+float(s)

def require(ok,why):
    if not ok: raise RuntimeError("실제 장면 검수 보류 · "+why)

def check_ending(root,scene,duration,start):
    try:
        cpu_end("<html><head></head>",scene,duration)
    except (ValueError,TypeError,KeyError,IndexError) as exc:
        raise RuntimeError("회색 요약 구성 재검토 · "+str(exc)) from exc
    path=f"04_assets/hb/scene_{scene['id']:03d}/index.html"
    # This legacy HTML probe checks the mixer's summary inputs. The actual
    # final is checked against the independent design proof by snapshot().
    source=root/"05_edit/pre-design.mp4"
    if not source.is_file():
        source=root/"05_edit/final.mp4"
    content=get(root,path)
    require('data-market="cpu-summary-v1"' in content, "CPU 요약 연출 확인")
    for i,item in enumerate(scene["summary"]):
        stop=scene["summary"][i+1]["at"] if i+1<len(scene["summary"]) else duration
        pos=start+item["at"]+.8*(stop-item["at"])
        sample=subprocess.run(["ffmpeg","-loglevel","error","-ss",str(pos),"-i",str(source),"-frames:v","1","-vf","scale=32:18:flags=area","-pix_fmt","rgb24","-f","rawvideo","-"],capture_output=True,timeout=30,check=True).stdout
        require(len(sample)==32*18*3,"실제 요약 영상 프레임")
        corner=sample[:3]
        require(15<=min(corner) and max(corner)<=80 and max(corner)-min(corner)<20, "회색 요약 배경")
        require(all(sum(sample[(9*32+x)*3:(9*32+x)*3+3])>360 for x in (3,13,23)), "세 관계 카드")
    return len(scene["summary"])

def documentary_only(mode,beat):
    return (mode=="documented" and beat.get("signals")==["primary"] and not beat.get("visual_need")
            and bool(beat.get("proof")) and all(p.get("kind")=="document" for p in beat["proof"]))


def document_match(scene,locked,rendered,proof,facts):
    """Match a continuous source clause, the cited filing and its displayed attribution."""
    if (scene.get("type")!="quote" or locked.get("tag")!="quote"
            or locked.get("kind")!="document" or rendered.get("kind")!="document"
            or locked.get("id")!=scene.get("id")):
        return None
    who,role,label,english,korean=(scene.get(k,"") for k in ("who","role","label","orig","quote"))
    if not all(isinstance(v,str) and v.strip() for v in (who,role,label,english,korean)):
        return None
    if not re.search("[가-힣]",korean) or locked.get("reference")!=label:
        return None
    fields={"source":who+" · "+role,"original":english,"text":korean}
    if not all(locked.get(k)==v==rendered.get(k) for k,v in fields.items()):
        return None
    locator=proof.get("locator","")
    url=re.match(r"https://www\.sec\.gov/Archives/edgar/data/\d+/\d+/[\w.-]+\.htm\b",locator)
    form=re.search(r"\b(?:8-K|10-Q)\b",locator)
    if not url or not form or not all(form[0] in s for s in (role,label)):
        return None
    if not any(url[0] in line.split() and form[0] in line and who in line for line in facts.splitlines()):
        return None
    if form[0]=="10-Q":
        note=re.search(r"주석\s*(\d+)",locator)
        ref=re.search(r"\bXBRL\s+R\d+\b",locator)
        if not note or not ref or ref[0] not in label or not all(
                re.search(r"주석\s*"+note[1]+r"\b",s) for s in (role,label)):
            return None
    else:
        exhibit=re.search(r"\bex(\d+\.\d+)\b",locator,re.I)
        if not exhibit or not re.search(r"\b"+re.escape(exhibit[1])+r"\b",label):
            return None
    for clause in re.findall(r'["“]([^"”]+)["”]',proof.get("claim","")):
        phrase=" ".join(clause.split())
        if (len(phrase)>=35 and len(re.findall("[A-Za-z]+",phrase))>=6
                and re.search(r"(?<!\w)"+re.escape(phrase)+r"(?!\w)"," ".join(english.split()),re.I)):
            return phrase
    return None


def verified_documents(root):
    # Lazy import avoids a circular dependency with the standalone bridge.
    from market_workflow_bridge import verify_design
    receipt=verify_design(root)
    load=lambda key:json.loads(get(root,"05_edit/market-design/"+key+".json"))
    verified,proof,design,script=map(load,("verified","proof","design","script.lock"))
    video_hash=verified["sha256"]["05_edit/final.mp4"]
    require(proof["video_sha256"]==video_hash==verified["sha256"]["05_edit/market-design/video.mp4"]
            and proof.get("frames_yuv_sha256") and proof.get("pcm_sha256"),"영상·음원 렌더 증빙")
    locked={s["id"]:s for s in script["rows"]}
    rendered={}
    start=0
    for row in design["timing"]:
        end=start+row["frames"]
        hits=[s for s in design["scenes"] if s["start_frame"]==start and s["end_frame"]==end]
        if len(hits)==1:
            rendered[row["scene"]]=hits[0]
        start=end
    return locked,rendered,get(root,"01_research/factsheet.md"),receipt,video_hash


def check_document(root,selected,beat,bundle,fps):
    locked,rendered,facts,receipt,video_hash=bundle
    result=[]
    for p in beat["proof"]:
        for scene in selected:
            key=scene["id"]
            target=rendered.get(key,{})
            excerpt=document_match(scene,locked.get(key,{}),target,p,facts)
            if not excerpt:
                continue
            frame=(target["start_frame"]+target["end_frame"])//2
            sample=subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(frame/fps),"-i",
                str(root/"05_edit/final.mp4"),"-frames:v","1","-vf","scale=320:180:flags=area",
                "-pix_fmt","gray","-f","rawvideo","-"],capture_output=True,check=True,timeout=30).stdout
            require(len(sample)==320*180 and all(
                sum(sample[320*y+x]>115 for y in range(25,140) for x in range(a,a+140))>100
                for a in (12,168)), "문서 양쪽 본문 프레임 "+str(key))
            result.append(dict(role=beat["role"],scene=key,frame=frame,source=target["source"],
                               excerpt=excerpt,locator=p["locator"],verified=receipt,video_sha256=video_hash,
                               frame_gray_sha256=hashlib.sha256(sample).hexdigest()))
            break
        else:
            raise RuntimeError("실제 장면 검수 보류 · 문서 원문·번역·공시 위치 "+beat["role"])
    return result


def check_sources(root,video,groups,index,directions=None):
    """Both entry points enforce the same source type and checked documentary evidence."""
    documents=[]
    bundle=None
    require(len(groups)==len(video["beats"])>0,"논점별 장면 연결")
    for i,(g,b) in enumerate(zip(groups,video["beats"])):
        d=directions[i] if directions is not None else {"role":b["role"],"blocks":[]}
        require(isinstance(g,list) and g and all(type(n)==int and n in index for n in g)
                and b["role"]==d["role"],"논점 대응 "+b["role"])
        selected=[index[n] for n in g]
        needs=set(b.get("signals",[])) | {p["kind"] for p in b.get("proof",[])} | {b.get("visual_need")}
        styles=set(d["blocks"])
        if "demo" in needs or "primary" in needs:
            styles.add("style-documentary")
        if "inside" in needs:
            styles.add("style-cutaway")
        if "style-interview" in styles or "speech" in needs:
            require(any(s["type"]=="bite" for s in selected),"원발언 누락 "+b["role"])
        for style in {"style-cutaway","style-documentary"}.intersection(styles):
            if (style=="style-documentary" and documentary_only(video["mode"],b)
                    and any(s["type"]=="quote" for s in selected)):
                if bundle is None:
                    bundle=verified_documents(root)
                fps=json.loads(get(root,"05_edit/market-design/design.json"))["fps"]
                documents.extend(check_document(root,selected,b,bundle,fps))
                continue
            blocked=("checklist","quote","bars","chart","chapter","outro","map_causal","versus","card","intro")
            require(any(s.get("visual_style")==style and s["type"] not in blocked
                        for s in selected),style+" "+b["role"])
    return documents


def audit(root,video,direction,profile):
    plan=json.loads(get(root,MAP))
    spec=json.loads(get(root,"02_script/hybrid.json"))
    timeline=json.loads(get(root,"05_edit/hybrid_timeline.json"))
    ass=get(root,"05_edit/subs.ass").splitlines()
    styles=[line.split(",") for line in ass if line.startswith("Style: Sub,")]
    require(len(styles)==1 and len(styles[0])==23 and styles[0][15:18]==["1","3","0"],"자막은 사각 받침 없이 3px 외곽선")
    subs=[line.split(",",9) for line in ass if line.startswith("Dialogue:")]
    captions=[(seconds(a[1]),seconds(a[2]),a[4]) for a in subs if len(a)==10 and a[9].strip()]
    require(plan["video"]==video and direction["mode"]==video["mode"],"구성 판본 불일치")
    rows=spec["scenes"]
    index={s["id"]:s for s in rows}
    require(len(rows)==len(index)==len(timeline)>0,"장면 수 또는 중복 ID")
    require(rows[-1]["type"]=="outro" and rows[-1].get("title") and rows[-1].get("beats"),"마지막 관계 요약")
    require(any(s["type"]=="chapter" for s in rows),"장 전환")
    require(rows[0].get("beats") and rows[0]["beats"][0].get("say"),"첫 발언 전 도입")
    groups=plan["scene_ids"]
    require(len(groups)==len(video["beats"])==len(direction["direction"])>0,"논점별 장면 연결")
    documents=check_sources(root,video,groups,index,direction["direction"])
    bites=[s for s in rows if s["type"]=="bite"]
    require(video["mode"]!="interview" or bites,"실제 발언 없음")
    cuts=json.loads(get(root,"02_script/cuts.json")) if bites else {}
    t=0
    spans=[]
    for s,row in zip(rows,timeline):
        key=s["id"]
        kind=s["type"]
        dur=float(row["dur"])
        require(row["scene"]==key and row["type"]==kind and math.isfinite(dur) and dur>0,"편집표와 완편 시각 불일치 "+str(key))
        spans.append(dict(scene=key,start=round(t,3),end=round(t+dur,3),type=kind))
        if kind=="chapter":
            require(s.get("look")==s.get("bg")=="photo" and s.get("bg_src") and s.get("num") and s.get("title") and s.get("subs",True) and any(t<=a<t+dur for a,_,_ in captions),"장 번호·제목·사진·자막 "+str(key))
        if kind=="bite":
            segs=cuts.get(str(key))
            start=t+(sum(row["beats"][-1])+.35 if row.get("beats") else 0)
            require(segs and all(i["end"]>i["start"]>=0 for i in segs) and any(start-.1<=a<t+dur and name in ("bite","bite2") for a,_,name in captions),"원발언 구간·자막 "+str(key))
            length=sum(i["end"]-i["start"] for i in segs)
            require(abs(t+dur-start-length-.45)<.22,"원발언 길이 "+str(key))
        t+=dur
    streams=media(root/"05_edit/final.mp4")
    require("audio" in streams and "video" in streams and Fraction(streams["video"]["avg_frame_rate"])==profile["design"]["fps"],"오디오나 프레임률")
    require(all(abs(float(streams[k]["duration"])-t)<.25 for k in ("audio","video")),"음성·영상·편집표 총 길이")
    summaries=check_ending(root,rows[-1],float(timeline[-1]['dur']),spans[-1]['start'])
    return dict(documents=documents,summary_probe="pre-design.mp4" if (root/"05_edit/pre-design.mp4").exists() else "final.mp4",summaries=summaries,mode=video["mode"],profile=profile["profile"],groups=groups,scenes=spans,seconds=t,bites=len(bites))


if __name__=="__main__":
    import sys
    from pathlib import Path
    root=Path(sys.argv[1]).resolve()
    plan=json.loads(get(root,MAP))
    rows=json.loads(get(root,"02_script/hybrid.json"))["scenes"]
    print(json.dumps(check_sources(root,plan["video"],plan["scene_ids"],{s["id"]:s for s in rows})))
