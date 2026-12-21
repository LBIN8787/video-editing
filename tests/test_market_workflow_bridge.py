"""No external APIs or uploads. Graph integration uses the installed local library."""
import json
import io
from pathlib import Path
import sys
from types import SimpleNamespace
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
import market_private_check as checks
import market_workflow_bridge as bridge
import local_routine as routine

SLUG = "20261216-market-deep-demo"
def outlook_example(video):
    data=json.loads(bridge.read(bridge.LAB/"orchestration/examples/market-outlook.json"))
    data["question"]=video["question"]
    item=data["items"][0]
    video["beats"][0]["proof"][0]["locator"]=item["source"]
    item["after"]="intro"
    scope={"purpose":"outlook","reason":"전망 비교","before":[item["before"]]}
    return scope,data


def test_outlook_review_gaps(tmp_path):
    video=dict(question="내년 수요가 늘까?",beats=[dict(proof=[{}])])
    scope,data=outlook_example(video)
    b=bridge.Bridge(tmp_path,tmp_path,"test","market-deep-watch")
    b.project=tmp_path/"projects"/SLUG
    write(b.scope,json.dumps(scope))
    with pytest.raises(bridge.RepairStructure,match="items"):
        b.check_outlook(video)
    write(b.outlook,json.dumps(data))
    b.check_outlook(video)
    write(b.project/"02_script/hybrid.json",json.dumps(dict(scenes=[dict(beats=[dict(say="other")])])))
    with pytest.raises(RuntimeError,match="1.source, 1.final_script"):
        b.check_final_outlook(video)
    with pytest.raises(bridge.RepairStructure,match="initial_script_mismatch"):
        b.check_outlook(video)
    scope["purpose"]="historical"
    assert bridge.outlook.audit(bridge.LAB,video,scope,data)==["outlook_classification"]
    video["question"]="지난해 수요는?"
    assert not bridge.outlook.audit(bridge.LAB,video,scope,{})
    scope["purpose"]="outlook"
    data["items"][0]["counter"]=""
    assert "items[0].counter" in bridge.outlook.audit(bridge.LAB,video,scope,data)

CMD = ["claude.exe", "-p", "--permission-mode", "default", "--model", "test"]


def write(p, text):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")

def scenes(root,video):
    kinds=["footage","chapter","footage","motionboard","outro"]
    if video["mode"]=="interview":
        kinds[2]="bite"
        write(root/"02_script/cuts.json",'{"3":[{"start":0.0,"end":0.55}]}')
    rows=[dict(id=i,type=k,beats=[dict(say="intro")]) for i,k in enumerate(kinds,1)]
    rows[1].update(look="photo",bg="photo",bg_src="real",num=1,title="왜?")
    rows[2]["visual_style"]="style-documentary"
    rows[0]["visual_style"]="style-documentary"
    rows[3]["visual_style"]="style-cutaway"
    rows[-1]["title"]="무엇이 달라지나?"
    rows[-1]["summary"]=[dict(at=0,claim="확인한 사실",nodes=[["가","나"],["다","라"],["마","바"]],limit="남은 한계")]
    write(root/"04_assets/hb/scene_005/index.html",'data-market="cpu-summary-v1"')
    write(root/"02_script/hybrid.json",json.dumps(dict(scenes=rows)))
    write(root/bridge.scene_check.MAP,json.dumps(dict(video=video,scene_ids=[[1,3,4] for b in video["beats"]])))
    write(root/"05_edit/hybrid_timeline.json",json.dumps([dict(scene=s["id"],type=s["type"],dur=6 if s["type"]=="outro" else 1,beats=[]) for s in rows]))
    write(root/"05_edit/subs.ass","Style: Sub,NanumGothic,52,&H00FFFFFF,&H00FFFFFF,&H00202020,&H6A1E2A44,1,0,0,0,100,100,0,0,1,3,0,2,80,80,48,1\nDialogue: 0,0:00:01.11,0:00:01.90,Sub,,0,0,0,,왜?\nDialogue: 0,0:00:02.00,0:00:02.50,Sub,bite2,0,0,0,,발언")
    return rows


def test_real_rendered_scene_guard(tmp_path):
    import subprocess
    root=tmp_path
    video={"mode":"interview","beats":[dict(role="evidence")]}
    direction={"mode":"interview","direction":[dict(role="evidence",blocks=["style-interview"])]}
    profile=json.loads(bridge.read(bridge.PROFILE))
    rows=scenes(root,video)
    subprocess.run(["ffmpeg","-loglevel","error","-f","lavfi","-i","color=c=0x252729:s=320x180:r=30:d=10,drawbox=x=20:y=70:w=280:h=45:c=white:t=fill","-f","lavfi","-i","sine=d=10","-c:v","libx264","-c:a","aac",str(root/"05_edit/final.mp4")],check=True)
    def check():
        return bridge.scene_check.audit(root,video,direction,profile)
    assert check()["bites"]==1
    write(root/"04_assets/hb/scene_005/index.html","old paper")
    with pytest.raises(RuntimeError,match="CPU 요약"):check()
    scenes(root,video)
    write(root/"02_script/cuts.json",'{"3":[{"start":0,"end":4.55}]}')
    with pytest.raises(RuntimeError,match="원발언 길이"):check()
    scenes(root,video)
    rows[2]["type"]="quote"
    write(root/"02_script/hybrid.json",json.dumps(dict(scenes=rows)))
    with pytest.raises(RuntimeError,match="원발언 누락"):check()
    video["mode"]=direction["mode"]="documented"
    direction["direction"][0]["blocks"]=["style-cutaway","style-documentary"]
    rows=scenes(root,video)
    assert check()["bites"]==0
    rows[3]["type"]="checklist"
    write(root/"02_script/hybrid.json",json.dumps(dict(scenes=rows)))
    with pytest.raises(RuntimeError,match="style-cutaway"):check()
    scenes(root,video)
    ass=(root/"05_edit/subs.ass").read_text(encoding="utf8")
    write(root/"05_edit/subs.ass",ass.replace(",1,3,0,2,",",3,14,0,2,"))
    with pytest.raises(RuntimeError,match="사각 받침"):check()
    write(root/"05_edit/subs.ass",ass.splitlines()[0])
    with pytest.raises(RuntimeError,match="장 번호"):check()
    scenes(root,video)
    write(root/bridge.scene_check.MAP,json.dumps(dict(video=video,scene_ids=[[91]])))
    with pytest.raises(RuntimeError,match="논점 대응"):check()


@pytest.mark.parametrize("job,example", [("market-daily", "structure"), ("market-deep-watch", "document"),
    ("market-deep-watch", "empty"), ("market-daily", "missing"), ("market-daily", "repair")])
def test_scheduled_chain(tmp_path, monkeypatch, job, example):
    if not bridge.PYTHON.is_file() or not bridge.LAB.is_dir():
        pytest.skip("local workflow venv and lab required")
    work = tmp_path / "work"
    wt = work / "episode"
    jobs = routine.load_jobs(routine.ROOT)
    for st in jobs[job]["steps"]:
        write(wt / st["prompt"], "mock stage")
    item = json.dumps(dict(project=SLUG))
    if example != "empty":
        write(wt/"inbox/deep-watch/queue/job.json", item)
    repair = example=="repair"
    if repair:
        example = "structure"
    if example not in ("empty", "missing"):
        video = json.loads(bridge.read(bridge.LAB/f"orchestration/examples/auto-market-{example}.json"))["materials"]["video"]
        scope,outlook=outlook_example(video)
        candidate = dict(id=SLUG, title=video["question"], event="측정치 변화", category="ai_rd",
                         primary=True, latest=True, published="2026-12-15", promotional=False,
                         source=outlook["items"][0]["source"], central=True, ai_link="추론 비용이 하락",
                         duplicate=False,prior_check="기존 회차와 별개", impact="수요 확대",
                         baseline="기존 추정", change="비용 감소",counter="설비 부족",signal="가동률")
        item=json.dumps(dict(project=SLUG, question=video["question"], topic_id=SLUG,
                             sources=[dict(url=candidate["source"])]))
        if job=="market-deep-watch":
            write(wt/"inbox/deep-watch/queue/job.json", item)
            scope.update(candidates=[candidate],topic_id=SLUG)
    monkeypatch.setattr(routine, "WORK", work)
    monkeypatch.setattr(routine, "load_jobs", lambda *_: jobs)
    monkeypatch.setattr(routine, "market_worktree", lambda *_: (wt, "test"))
    monkeypatch.setattr(routine, "require_opus_agent", lambda *_: None)
    monkeypatch.setattr(routine, "agent_cmd", lambda *a, **kw: (CMD, "mock"))
    monkeypatch.setattr(routine, "notify", lambda *_: None)
    monkeypatch.setattr(sys, "argv", ["local_routine.py", job])
    output = io.StringIO()
    monkeypatch.setattr(sys, "stdout", SimpleNamespace(reconfigure=lambda **kw: None, write=output.write, flush=output.flush))
    monkeypatch.delenv("YTFLOW_HOLD_PUBLISH", raising=False)
    real = routine.dt.datetime
    class Fixed(real):
        @classmethod
        def now(cls):
            return real(2026, 12, 16, 8)
    monkeypatch.setattr(routine.dt, "datetime", Fixed)
    real_run = bridge.subprocess.run
    calls = []
    stages = (["collect", "judge"] if job == "market-daily" else []) + ["structure", "make", "review_opus", "review"]
    if repair:
        stages.insert(stages.index("make"),"structure")
    def mock_run(cmd, **opts):
        if str(bridge.LAB/"shared/check.py") in cmd:
            return real_run(cmd, **opts)
        if cmd[0] == str(bridge.PYTHON):
            assert cmd[1:3] == ["-c", bridge.GRAPH]
            return real_run(cmd, **opts)
        if cmd[0] == "claude.exe":
            stage = stages.pop(0)
            assert "Claude·Codex 공통 기준 sha256:" in opts["input"]
            assert ("shared/visual/index.md]" in opts["input"].replace(chr(92), "/")) == (stage not in {"collect", "judge"})
            calls.append(stage)
            assert opts["env"]["YTFLOW_HOLD_PUBLISH"] == "1"
            assert "--allowedTools" in cmd and "WebSearch" in cmd
            assert all("yt-publish" not in x and "push" not in x and x not in ("Bash", "Edit") for x in cmd)
            profile = json.loads(bridge.read(bridge.PROFILE))
            assert profile["profile"] in opts["input"]
            if stage in ("structure", "make", "review_opus", "review"):
                assert json.dumps(profile,ensure_ascii=False) in opts["input"]
            if stage in ("make", "review_opus", "review"):
                assert f"확정 경로는 {video['mode']}" in opts["input"]
            if stage == "collect" and example != "missing":
                write(wt/"DEEP_SCAN.md","```market-candidates\n"+json.dumps([candidate])+"\n```")
            if stage == "judge":
                write(wt/"DEEP_WATCH.json",item)
            if stage == "structure":
                write(wt/"MARKET_SCOPE_20261216-080000-000000.json",json.dumps(scope))
                write(wt/"MARKET_OUTLOOK_20261216-080000-000000.json",json.dumps(outlook))
                plan = json.loads(json.dumps(video))
                if repair and "structure" in stages:
                    plan["beats"][0]["signals"].append("primary")
                elif repair:
                    assert "shot_without_evidence" in opts["input"]
                write(wt/"MARKET_PLAN_20261216-080000-000000.json",json.dumps(plan))
            if stage == "make":
                write(wt/"projects"/SLUG/"01_research/factsheet.md",outlook["items"][0]["source"])
                assert video["question"] in opts["input"]
                assert f"Bash(python -m ytflow hybrid {SLUG})" in cmd
                for path in ("02_script/hybrid.json", "02_script/script_review.md", "05_edit/final.mp4", "05_edit/youtube.md"):
                    write(wt/"projects"/SLUG/path, "QA fixture")
                scenes(wt/"projects"/SLUG,video)
            if stage == "review_opus":
                write(wt/"MARKET_OPUS_20261216-080000-000000.md", f"MARKET_OPUS_PASS {SLUG}\nreviewed")
            if stage == "review":
                write(wt/"LOCAL_RESULT.md",f"MARKET_PRIVATE_PASS {SLUG}\nreviewed")
            return SimpleNamespace(returncode=0, stdout="ok", stderr="")
        assert cmd[1:10] == ["-m","ytflow","yt-publish",SLUG,"--at","none","--privacy","private","--via"]
        assert cmd[10] == "here"
        calls.append("preview" if "--dry-run" in cmd else "upload")
        return SimpleNamespace(stdout='{"privacy":"private","publishAt":null,"playlist":null}')
    monkeypatch.setattr(bridge.subprocess, "run", mock_run)
    monkeypatch.setattr(bridge.scene_check,"check_ending",lambda *a:1)
    monkeypatch.setattr(bridge,"verify_design",lambda project,edition:"fixture-design")
    monkeypatch.setattr(bridge.scene_check,"media",lambda p:dict(audio=dict(duration=10),video=dict(duration=10,avg_frame_rate="30/1")))
    def duplicate(p):
        calls.append("duplicate")
        return dict(ok=True)
    def verify(p):
        calls.append("verify")
        return dict(ok=True, privacy="private",video_id="mock")
    monkeypatch.setattr(checks, "duplicate_check",duplicate)
    monkeypatch.setattr(checks, "verify_private",verify)
    if example == "missing":
        with pytest.raises(SystemExit) as err:
            routine.main()
        assert err.value.code == 3 and calls == ["collect"]
        assert "collect 실패" in output.getvalue() and "DEEP_SCAN.md 누락" in output.getvalue()
        return
    routine.main()
    if example == "empty":
        assert "심층 대기열 0건" in output.getvalue() and "대기 일감 없음" in output.getvalue()
        assert not calls
        return
    assert "비공개 확인 https://youtu.be/mock" in output.getvalue()
    assert not stages
    assert calls[-6:] == ["review_opus","review","preview","duplicate","upload","verify"]
    assert bridge.pending(work/"_local", [wt/"inbox/deep-watch/queue/job.json"]) == []
    graph = next((work/"_local/market-workflow").glob("*/graph.json"))
    assert json.loads(bridge.read(graph.parent/"scene-review.json"))["mode"]==video["mode"]
    if repair:
        assert "구성 보완 1회" in output.getvalue()
        assert (graph.parent/"initial/graph.json").is_file()
    assert bridge.digest(graph.parent / bridge.PROFILE.name) == bridge.digest(bridge.PROFILE)
    report = json.loads(bridge.read(graph))["report"]
    assert report["complete"] and report["engine"]=="langgraph"


def test_bad_name():
    for name in ("../secret",SLUG+" && echo x",SLUG+"/etc",SLUG+";cmd"):
        with pytest.raises(ValueError):
            bridge.project_name(dict(project=name))


@pytest.mark.parametrize("reason", ["hold", "preview", "duplicate", "pending"])
def test_no_publication_on_hold(tmp_path, monkeypatch, reason):
    b = bridge.Bridge(tmp_path,tmp_path,"20261216-080000-000000","market-daily")
    write(tmp_path/"DEEP_WATCH.json",json.dumps(dict(project=SLUG)))
    b.bind()
    def dry(cmd, **opts):
        assert "--dry-run" in cmd
        return SimpleNamespace(stdout=json.dumps(dict(privacy="public" if reason=="preview" else "private",publishAt=None,playlist=None)))
    monkeypatch.setattr(bridge.subprocess, "run",dry)
    monkeypatch.setattr(checks,"duplicate_check",lambda p: dict(ok=reason!="duplicate", reason="duplicate"))
    if reason == "pending":
        write(bridge.receipt(tmp_path,SLUG).with_suffix(".pending"),"earlier")
    with pytest.raises((RuntimeError,FileExistsError)):
        b.publish(dict(YTFLOW_HOLD_PUBLISH="1" if reason=="hold" else ""),[])



def test_pending_and_shared_lock(tmp_path):
    with bridge.market_lock(tmp_path):
        assert bridge.market_lock(tmp_path) is None
    with bridge.market_lock(tmp_path):
        item = tmp_path/"job.json"
        write(item,json.dumps(dict(project=SLUG)))
        write(bridge.receipt(tmp_path,SLUG).with_suffix(".pending"),"pending")
        logs = []
        assert not bridge.pending(tmp_path,[item],logs.append)
        assert SLUG in logs[0]


def test_market_worktree_reports_and_preserves(tmp_path, monkeypatch):
    root = tmp_path/"runner"
    remote = tmp_path/"remote"
    remote.mkdir()
    git = routine.git
    git(remote,"init","-b","main")
    git(remote,"-c","user.name=Test","-c","user.email=test@example.invalid","commit","--allow-empty","-m","test")
    git(tmp_path,"clone",str(remote),str(root))
    monkeypatch.setattr(routine,"ROOT",root)
    monkeypatch.setattr(routine,"WORK",tmp_path/"work")
    write(root/"untouched.md","user content")
    logs = []
    wt, _ = routine.market_worktree("market-daily",logs.append)
    assert "로컬 변경 1항목" in logs[0] and "변경 목록 보존" in logs[1]
    sha = git(remote,"rev-parse","HEAD").strip()
    assert sha[:12] in logs[1] and git(wt,"rev-parse","HEAD").strip()==sha
    assert bridge.read(root/"untouched.md")=="user content"

def test_channel_portrait_only_on_matching_real_photo(tmp_path):
    import shutil
    if not (bridge.THUMB/"render.py").is_file():
        pytest.skip("local channel asset kit required")
    wt = tmp_path/"wt"
    target = wt/"ytflow/stages/thumbnail.py"
    write(target,'from __future__ import annotations\n'
        'def render(project: Project, spec: dict, v: dict) -> tuple[Image.Image, list]:\n    return "existing"\n')
    source = target.read_bytes()
    assert bridge.prepare_thumbnail(wt,tmp_path)
    assert bridge.prepare_thumbnail(wt,tmp_path)
    assert (tmp_path/"thumbnail.py.before").read_bytes()==source
    namespace = dict(json=json)
    exec(target.read_text(encoding="utf-8"), namespace)
    render = namespace["render"]
    path = wt/"projects"/SLUG
    project = SimpleNamespace(path=path,dir=lambda _:path/"02_script")
    spec = project.dir("script")/"thumbnail_spec.json"
    sample=json.loads(bridge.read(bridge.THUMB/"example.json"))
    v=dict(layout="person",id="B",lines=sample["B"]["lines"])
    assert render(project,{},v)=="existing"
    write(spec, json.dumps(sample))
    with pytest.raises(ValueError):
        render(project,{},v)
    shutil.copyfile(bridge.THUMB/"lisa.jpg",spec.parent/"lisa.jpg")
    with pytest.raises(ValueError):
        render(project,{},dict(v,lines=["X","Y"]))
    assert render(project,{},dict(v,layout="photo"))=="existing"
    from PIL import Image, ImageChops
    image, boxes = render(project,{},v)
    assert image.size==(1280,720) and len(boxes)==2
    expected=Image.open(bridge.THUMB/"thumbnail_B.png").convert("RGB")
    assert not ImageChops.difference(expected,image).getbbox()

def test_renderer_pins_and_transition(tmp_path):
    wt, base, home = [tmp_path/k for k in ("wt", "base", "home")]
    base.mkdir()
    path = wt/"ytflow/stages/hyper.py"
    write(path, 'TOOLS = config.ROOT / "tools" / "hyperframes"\n')
    write(wt/"tools/external.json",json.dumps({"tools":[{"name":"hyperframes","packages":["gsap@3.13.0"]}]}))
    root = home/"market-runtime/hyperframes-0.8.190/node_modules"
    write(root/"gsap/package.json",'{"version":"3.12.0"}')
    with pytest.raises(RuntimeError, match="gsap"):
        bridge.prepare_runtime(wt,base,home)
    write(root/"gsap/package.json",'{"version":"3.13.0"}')
    for f in (".bin/hyperframes.cmd","gsap/dist/gsap.min.js","roughjs/bundled/rough.cjs.js"):
        write(root/f,"mock")
    assert bridge.prepare_runtime(wt,base,home)
    assert "market-runtime" in path.read_text()
    assert "market-runtime" not in (base/"hyper.py.before").read_text()
    hp = wt/"ytflow/stages/hybrid.py"
    write(hp,(bridge.ROOT/"ytflow/stages/hybrid.py").read_text(encoding="utf8"))
    assert bridge.prepare_chapter(wt,base)
    assert bridge.prepare_chapter(wt,base)
    assert hp.read_text().count("market_design_gate.py")==1
    assert "pinned_motion.render(project)" not in hp.read_text()
    assert "_market_design('plan')" in hp.read_text()
    assert hp.read_text().count("_market_design('render')")==2
    assert "measured_plan.append((sc,bt,dur))" in hp.read_text()
    assert hp.read_text().count('border_style=1,outline_w=3')==1
    assert hp.read_text().count("market-chapter")==1
    assert "cpu_end(html,sc,dur)" in hp.read_text() and hp.with_name("market_summary.py").is_file()
    assert "gblur=sigma=14" in hp.read_text()
    design = json.loads(bridge.read(bridge.PROFILE))["design"]
    assert all(design[key] in hp.read_text() for key in ("number_color","title_color"))
    assert "chapter_public" not in (base/"hybrid.py.before").read_text()


def test_local_review_held_before_new_make_and_submission(tmp_path):
    item = tmp_path / "DEEP_WATCH.json"
    write(item, json.dumps(dict(project=SLUG)))
    b = bridge.Bridge(tmp_path, tmp_path, "20261216-120000-000000", "market-deep-watch")
    b.bind()
    write(bridge.local_hold(tmp_path, SLUG), "local review only")
    events = []
    assert bridge.pending(tmp_path, [item], events.append) == []
    assert "로컬 검토" in events[0]
    with pytest.raises(RuntimeError, match="로컬 검토 전용"):
        b.bind()
    with pytest.raises(RuntimeError, match="제출 보류"):
        b.publish({}, [])

def test_reject_legacy_render_without_design_proof(tmp_path):
    write(tmp_path/"05_edit/final.mp4","legacy")
    with pytest.raises(RuntimeError, match="디자인 검수 실패"):
        bridge.verify_design(tmp_path)
