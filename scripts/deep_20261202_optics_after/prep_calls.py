# 광학 실적 뒤 편 — 실적 콜 원음(소리만) → 발언 장면용 영상 + 단어 시각 받아쓰기
# python scripts/deep_20261202_optics_after/prep_calls.py  → 04_assets/footage/<key>.mp4 · _src/call_cuts.json
# 원음: Drive cache/clips/<프로젝트>/raw/*.m4a (01_research/call_cuts.md — 회사 콜 원음, 해설·편집 없음)
# 화면: 콜에는 영상이 없으므로 '실적 콜 원음' 카드(말한 사람·콜 이름·날짜) + 말에 맞춰 움직이는 파형. 얼굴 사진은 같은 사람의 공식 방송 화면에서.
import json
import os
import pathlib
import re
import subprocess

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[2]
P = ROOT / "projects" / "20261202-market-deep-optics-after-earnings"
FD = P / "04_assets/footage"
SRC = FD / "_src"
SRC.mkdir(parents=True, exist_ok=True)
RAW = pathlib.Path(os.environ.get("YTFLOW_DRIVE", r"G:\내 드라이브\ytflow")) / "cache/clips/20261202-market-deep-optics-after-earnings/raw"
COPPER = ROOT.parent / "routine-market-daily/projects/20261203-market-deep-copper-to-light/04_assets/footage/_src"
FONT = ROOT / "ytflow/assets/fonts"
M, C = "ltaH_u2_qIE", "rNUe3JpMNS4"
CALL = {M: "마벨 FY27 3분기 실적 콘퍼런스 콜 · 2026년 12월 1일(미국)", C: "크리도 FY27 2분기 실적 콘퍼런스 콜 · 2026년 12월 1일(미국)"}
PEOPLE = {"murphy": ("맷 머피", "마벨 테크놀로지 최고경영자", (COPPER / "loT1JN6_V1g.mp4", 20, (0.385, 0.11, 0.165, 0.29))),
          "durn": ("댄 더른", "마벨 테크놀로지 재무책임자", None),
          "brennan": ("빌 브레넌", "크리도 최고경영자", (COPPER / "brennan_full.mp4", 45, (0.11, 0.09, 0.22, 0.40))),
          "fleming": ("댄 플레밍", "크리도 재무책임자", None)}

# (키, 원음, 말한 사람, [ (시작, 끝, [(이 조각이 시작하는 영어 낱말|None, 한글), ...]), ... ])  — 시각은 call_cuts.md
B = [
    ("c_now", M, "murphy", [(585.85, 598.10, 'the transition', 'next year', [(None, "랙 안 GPU 연결(스케일업)에서 구리에서 빛으로의 전환이 지금 일어나고 있습니다."),
                                              ("while copper", "구리와 빛은 한동안 함께 쓰이겠지만,"),
                                              ("customers are", "고객들은 이르면 내년부터 공격적인 광 배치를 이미 계획하고 있습니다.")])]),
    ("c_zero", M, "murphy", [(2254.03, 2260.03, 'which is', 'production', [(None, "랙 안을 빛으로 잇는 사업은 말 그대로 지금 매출이 사실상 0입니다."),
                                                 ("we're really", "사실상 양산 전 단계입니다.")])]),
    ("c_fy28", M, "murphy", [(1406.34, 1414.30, "marvell's fiscal", 'earnings call', [(None, "마벨의 내년 회계연도 매출 전망은 지난 실적 발표 이후 180억 달러에서 220억 달러 넘게로, 25% 가까이 올라갔습니다.")])]),
    ("c_margin", M, "durn", [(1791.15, 1806.93, 'we now', 'quarter ago', [(None, "내년 회계연도 매출총이익률(팔아서 남기는 비율)은"),
                                                 ("in the same", "이번 4분기 전망과 같은 59~60% 범위로 봅니다."),
                                                 ("and above", "한 분기 전 말씀드린 58% 수준보다 높습니다.")])]),
    ("c_tight", M, "murphy", [(3091.53, 3100.79, "it's still", 'per se', [(None, "생산능력 면에서는 여전히 매우 빠듯합니다."),
                                                  ("we haven't", "근본적으로 풀린 것은 아직 보지 못했습니다.")]),
                              (3158.33, 3160.59, 'the demand', 'very strong', [(None, "수요는 여전히 아주, 아주 강합니다.")])]),
    ("c_half", C, "brennan", [(245.91, 252.15, 'during q2', 'total revenue', [(None, "2분기에 가장 큰 고객 가운데 한 곳이 수요를 앞당겼고,"),
                                                ("representing", "그 고객이 전체 매출의 약 50%를 차지했습니다.")])]),
    ("c_top3", C, "fleming", [(959.33, 975.27, 'our top', 'coming quarters', [(None, "2분기 최종 고객 상위 세 곳이 각각 매출의 10% 이상이었습니다."),
                                                ("as a reminder", "고객 구성은 분기마다 달라질 수 있습니다."),
                                                ("we expect", "앞으로 몇 분기 동안은 세 곳에서 다섯 곳이 10%를 넘을 것으로 봅니다.")])]),
    ("c_1b", M, "murphy", [(636.27, 646.31, 'we now', '2029', [(None, "랙 안을 빛으로 잇는 매출이 내년 회계연도 말에는 1년에 10억 달러꼴을 넘고,"),
                                             ("with this", "그다음 해에는 수십억 달러로 커질 것으로 봅니다.")])]),
    ("c_scaleout", M, "murphy", [(506.25, 509.83, 'and our', 'significantly', [(None, "최신 1.6테라 광모듈은 대량 생산에 들어가 크게 늘고 있습니다.")]),
                                 (516.85, 521.25, 'scale', 'strong pace', [(None, "랙과 랙 사이 연결(스케일아웃)은 여전히 우리의 가장 큰 사업이고, 믿기 어려울 만큼 빠른 속도로 계속 크고 있습니다.")])]),
    ("c_across", M, "murphy", [(492.55, 500.61, 'in fact', 'communicated', [(None, "데이터센터와 데이터센터 사이 연결 매출은 벌써 1년에 10억 달러꼴에 다가가고 있습니다."),
                                                 ("well ahead", "이전에 말씀드린 내년 회계연도보다 훨씬 이릅니다.")])]),
    ("c_ether", M, "murphy", [(838.40, 845.76, 'our leading', 'switches', [(None, "주요 고객들은 랙 안 연결을 이더넷 방식으로 하기로 확실히 옮겨 왔고,"),
                                               ("and away", "전용 UALink 스위치에서는 멀어졌습니다.")]),
                              (847.22, 851.68, 'based on', 'switches', [(None, "고객들의 이런 결정을 보면, 전용 UALink 스위치를 위한 시장은 더는 없다고 봅니다.")]),
                              (902.90, 909.36, 'we expect', 'billion', [(None, "이 사업 매출은 내년 회계연도에 더 빨리 커져 10억 달러를 크게 넘을 것입니다.")])]),
    ("c_wins", M, "murphy", [(2398.42, 2402.82, 'and in', 'always wins', [(None, "결국, 네트워크 업계에서 하는 말이 있습니다. 이더넷은 늘 이깁니다.")])]),
    ("c_xai", C, "brennan", [(1275.30, 1297.92, 'there are', 'customers', [(None, "가리킬 수 있는 사례가 있습니다. xAI 가 그중 하나인데, 빛에서 AEC(칩 단 구리 케이블)로, 빛에서 구리로 통째로 바꿨습니다."),
                                                 ("and really", "그 이유는 사실 신뢰성, 클러스터 네트워크의 신뢰성이었습니다."),
                                                 ("and this concept", "연결이 끊겼다 붙는 일을 없애는 것이 모든 고객의 가장 큰 관심사입니다.")])]),
    ("c_inrack", C, "brennan", [(539.35, 542.19, 'within the', 'reliability', [(None, "랙 안에서는 신뢰성 때문에 구리가 여전히 매력적입니다.")])]),
    ("c_big4", M, "murphy", [(3663.86, 3675.40, 'somewhere between', 'neo', [(None, "출하되는 광모듈의 85%에서 90% 정도가 미국 4대 대형 클라우드로, 또는 미국 안으로 갑니다."),
                                                 ("they're not", "신생 AI 클라우드 회사로 가는 것이 아닙니다.")])]),
    ("c_capex", M, "murphy", [(2143.47, 2149.87, 'i mean', 'years', [(None, "지난 몇 년의 엄청난 증가 뒤에, 아마 15%에서 20% 범위로 가정했습니다.")])]),
    ("c_line", C, "brennan", [(2177.85, 2186.97, "we've never", 'aec', [(None, "전체 설비투자, 그리고 설비투자 증가율과 우리 구리 케이블(AEC) 성장 사이에 직선을 그어 본 적이 없습니다.")])]),
    ("c_inv", M, "durn", [(1703.03, 1713.20, 'inventory at', 'revenue growth', [(None, "3분기 말 재고는 16억 4,000만 달러였습니다."),
                                              ("that's up", "앞으로의 매출 성장을 위해 공급을 늘리면서 전 분기보다 21% 늘었습니다.")]),
                          (1952.87, 1958.91, 'we remain', '2027', [(None, "올해 공급처에 생산을 미리 잡아 두는 돈, 약 10억 달러를 먼저 낼 계획도 그대로입니다.")])]),
    ("c_noinv", C, "brennan", [(2365.87, 2370.87, "we're not", 'right now', [(None, "고객이 재고를 깔고 앉아 있다는 신호는 전혀 보이지 않습니다. 지금은 오히려 그 반대입니다.")])]),
    ("c_7m", C, "brennan", [(292.1, 298.9, "for connections", "efficiency", [(None, "7미터까지의 연결에서는, 꽂아 쓰는 구리 케이블(AEC)이 신뢰성과 전력 효율에서 매력적입니다.")])]),
    ("c_short", C, "brennan", [(505.0, 514.9, "for scale", "distances", [(None, "랙과 랙 사이 같은 네트워크에서도,"),
                                                                     ("copper remains", "짧은 거리는 여전히 구리가 매력적이고,"),
                                                                     ("and conventional", "먼 거리는 기존 광 연결이 여전히 중요합니다.")])]),
    ("c_why", M, "murphy", [(568.0, 583.6, "these architectures", "switch", [(None, "랙 안 연결은 랙과 랙 사이보다 훨씬 많은 데이터를 좁은 자리에서 주고받아야 하고,"),
                                                                          ("while also", "지연은 더 짧게, 전기는 덜 써야 합니다."),
                                                                          ("traditional pluggable", "지금처럼 꽂아 쓰는 광모듈로는 이걸 맞출 수 없습니다."),
                                                                          ("instead", "그래서 광학을 칩과 스위치 훨씬 가까이 붙여야 합니다.")])]),
    ("c_inning", M, "murphy", [(3389.81, 3403.85, 'but as', 'systems', [(None, "앞서 말씀드렸듯,"),
                                                   ("it is", "기업들이 랙 안을 빛으로 잇는 방식을 받아들이는 것은 이제 1회 초입니다.")])]),
]
FIX = {"it is that the first inning": "it is at the first inning", "it is the first inning": "it is at the first inning", "XAI": "xAI",
       "scale of optics": "scale-up optics", "top 3N customers": "top three end customers", "ScaleOut Interconnect": "Scale-out interconnect",
       "scale across": "scale-across", "NeoCloud": "neo clouds", "UAL switches": "UAL switches"}   # call_cuts.md '녹취와 다른 점'

_model = None


def whisper(wav):
    global _model
    if _model is None:
        from faster_whisper import WhisperModel
        _model = WhisperModel("medium.en", device="cpu", compute_type="int8")
    import numpy as np   # av 판 차이로 파일 경로를 못 열어 16kHz 배열로 넘김
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(wav), "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    segs, _ = _model.transcribe(np.frombuffer(pcm, np.float32), language="en", word_timestamps=True, beam_size=5, vad_filter=False)
    return [{"w": w.word, "s": w.start, "e": w.end} for s in segs for w in s.words]


def norm(s):
    return re.sub(r"[^a-z0-9']", "", s.lower().replace("’", "'"))


def card(key, who):
    name, role, face = PEOPLE[who]
    bg = Image.new("RGB", (1920, 1080), (21, 23, 28))
    d = ImageDraw.Draw(bg)
    for r in range(900, 0, -30):   # 가운데 살짝 밝게
        c = 21 + int(10 * (1 - r / 900))
        d.ellipse([960 - r * 1.4, 470 - r, 960 + r * 1.4, 470 + r], fill=(c, c + 2, c + 7))
    plain = bg.copy()
    fx = 330
    if face:
        f = SRC / f"face_{who}.png"
        if not f.exists():
            vid, t, (x, y, w, h) = face
            tmp = SRC / f"face_{who}.jpg"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(vid), "-frames:v", "1", str(tmp)], check=True)
            im = Image.open(tmp)
            W_, H_ = im.size
            im = im.crop((int(x * W_), int(y * H_), int((x + w) * W_), int((y + h) * H_))).resize((300, 300), Image.LANCZOS)
            mask = Image.new("L", (300, 300), 0)
            ImageDraw.Draw(mask).rounded_rectangle([0, 0, 299, 299], 28, fill=255)
            im.putalpha(mask)
            im.save(f)
        bg.paste(Image.open(f), (fx, 250), Image.open(f))
        tx = fx + 360
    else:
        tx = fx
    d = ImageDraw.Draw(bg)
    d.text((fx, 180), "실적 콘퍼런스 콜 원음", font=ImageFont.truetype(str(FONT / "NanumGothic-ExtraBold.ttf"), 30), fill=(60, 200, 200))
    d.text((tx, 285), name, font=ImageFont.truetype(str(FONT / "BlackHanSans-Regular.ttf"), 92), fill=(245, 245, 245))
    d.text((tx, 410), role, font=ImageFont.truetype(str(FONT / "NanumGothic-Bold.ttf"), 36), fill=(200, 204, 212))
    return plain, bg


def main():
    out = {}
    for key, src, who, segs in B:
        allw, parts, cuts, off = [], [], [], 0.0
        for i, (a, b, first, last, pieces) in enumerate(segs):
            wa, wb = a - 2.0, b + 4.0
            wav = SRC / f"{key}_{i}.wav"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{wa:.2f}", "-t", f"{wb - wa:.2f}", "-i", str(RAW / f"{src}.m4a"),
                            "-ac", "1", "-ar", "44100", str(wav)], check=True)
            wj = SRC / f"{key}_{i}.words.json"   # 받아쓰기는 한 번만 (다시 돌릴 때 카드·자르기만)
            if not wj.exists():
                wj.write_text(json.dumps(whisper(wav)), encoding="utf-8")
            allw = json.loads(wj.read_text(encoding="utf-8"))
            # 경계는 시각이 아니라 공식 녹취의 첫 낱말·끝 낱말로 (받아쓰기 모델마다 시각이 0.3초쯤 어긋남)
            nw = [norm(w["w"]) for w in allw]
            ft, lt = [norm(x) for x in first.split()], [norm(x) for x in last.split()]
            hit = lambda j, tok: all(j + q < len(nw) and nw[j + q].startswith(tok[q]) for q in range(len(tok)))
            fs = [j for j in range(len(nw)) if hit(j, ft)]
            assert fs, (key, first, " ".join(w["w"] for w in allw))
            j0 = min(fs, key=lambda j: abs(allw[j]["s"] + wa - a))
            ls = [j for j in range(j0, len(nw)) if hit(j, lt)]
            assert ls, (key, last, " ".join(w["w"] for w in allw))
            j1 = min(ls, key=lambda j: abs(allw[j + len(lt) - 1]["e"] + wa - b)) + len(lt) - 1
            ws = allw[j0:j1 + 1]
            s0, e0 = ws[0]["s"], ws[-1]["e"]
            pa, pb = max(0, s0 - 0.35), min(wb - wa, e0 + 0.45)
            # 조각 나누기
            starts = [0]
            nw = [norm(w["w"]) for w in ws]
            for ph, _ in pieces[1:]:
                tok = [norm(x) for x in ph.split()]
                hit = next((j for j in range(starts[-1] + 1, len(nw)) if nw[j:j + len(tok)] == tok), None)
                assert hit is not None, (key, ph, " ".join(w["w"] for w in ws))
                starts.append(hit)
            starts.append(len(ws))
            subs = []
            for k, (_, ko) in enumerate(pieces):
                grp = ws[starts[k]:starts[k + 1]]
                en = "".join(w["w"] for w in grp).strip()
                for x, y in FIX.items():
                    en = en.replace(x, y)
                subs.append({"t": round(grp[0]["s"] - s0, 3), "ko": ko, "en": en})
            parts.append((wav, pa, pb))
            cuts.append({"key": subs[0]["en"], "start": round(off + s0 - pa, 2), "end": round(off + e0 - pa, 2), "score": 1, "subs": subs})
            off += pb - pa
        # 소리 잇기
        cat = SRC / f"{key}.wav"
        fl = "".join(f"[{i}:a]atrim={pa:.3f}:{pb:.3f},asetpts=PTS-STARTPTS[a{i}];" for i, (_, pa, pb) in enumerate(parts))
        fl += "".join(f"[a{i}]" for i in range(len(parts))) + f"concat=n={len(parts)}:v=0:a=1[o]"
        cmd = ["ffmpeg", "-v", "error", "-y"]
        for w, _, _ in parts:
            cmd += ["-i", str(w)]
        subprocess.run(cmd + ["-filter_complex", fl, "-map", "[o]", str(cat)], check=True)
        plain, full = card(key, who)
        d = ImageDraw.Draw(full)
        d.text((330 if not PEOPLE[who][2] else 690, 470), CALL[src], font=ImageFont.truetype(str(FONT / "NanumGothic-Regular.ttf"), 30), fill=(150, 156, 166))
        plain.save(SRC / f"{key}_plain.png")
        full.save(SRC / f"{key}_card.png")
        mp4 = FD / f"{key}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i", str(SRC / f"{key}_plain.png"),
                        "-loop", "1", "-framerate", "30", "-i", str(SRC / f"{key}_card.png"), "-i", str(cat),
                        "-filter_complex",
                        "[2:a]showwaves=s=1260x150:mode=cline:rate=30:colors=0x3cc8c8:scale=sqrt,format=rgba[w];"
                        "[0:v][1:v]overlay=enable='gte(t,0.35)'[b];[b][w]overlay=330:600:enable='gte(t,0.35)',format=yuv420p[v]",
                        "-map", "[v]", "-map", "2:a", "-shortest", "-c:v", "libx264", "-crf", "20", "-preset", "medium",
                        "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(mp4)], check=True)
        out[key] = {"cuts": cuts, "who": who, "src": src}
        print(key, round(off, 1), "초 |", " / ".join(s["en"][:50] for c in cuts for s in c["subs"]))
    (SRC / "call_cuts.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
