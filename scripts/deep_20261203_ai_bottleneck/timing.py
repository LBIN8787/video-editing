# B 판: 박자 음성(이미 있으면 재사용)으로 그래픽 장면(footage gfx_*)마다 박자 시각·단어 시각·길이 → 02_script/gfx_timing.json
# (양자 편 scripts/pqc_20261203/timing.py 와 같은 방식)
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from ytflow.project import Project
from ytflow.stages import hybrid as hb

P = pathlib.Path(sys.argv[1]); pr = Project.open(str(P))
spec = json.loads((P / "02_script/hybrid.json").read_text(encoding="utf-8"))
durs = hb.voice(pr, spec); out = {}
vdir = pr.dir("voice")
for sc in spec["scenes"]:
    src = (sc.get("clip") or {}).get("src", "")
    if sc["type"] != "footage" or not src.startswith("gfx_"):
        continue
    bt, dur = hb.timing(sc, durs); words = []
    for k, (t0, d) in enumerate(bt):
        wj = vdir / f"hb_{sc['id']:03d}_{k}.words.json"
        ws = json.loads(wj.read_text(encoding="utf-8")) if wj.exists() else []
        words.append([[w.get("w") or w.get("text") or w.get("word"), t0 + float(w.get("s", w.get("start", 0))), t0 + float(w.get("e", w.get("end", 0)))]
                      for w in ws] if ws and isinstance(ws[0], dict) else [])
    out[src] = {"id": sc["id"], "dur": dur, "beats": bt, "words": words}
    print(src, sc["id"], round(dur, 1), [round(b[0], 1) for b in bt], "words", [len(w) for w in words])
(P / "02_script/gfx_timing.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
