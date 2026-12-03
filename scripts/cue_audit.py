"""등장 낱말 점검 — hybrid.json 의 줄·막대·박자 등장 낱말(t·at·motion.t)이 실제 내레이션에 있는지.

없으면 렌더러가 그 낱말 시각을 못 찾아 첫 박자로 보내거나 늦게 띄운다 → 아이콘이 앞 줄 아이콘과 겹치거나(2026-12-03 ASIC 1편 #33)
말과 화면이 어긋난다. 렌더 전에 돌린다 (skills/video-pitfalls).

  python scripts/cue_audit.py projects/<프로젝트>
"""
import json
import sys
from pathlib import Path


def audit(proj: Path) -> list[tuple]:
    d = json.loads((proj / "02_script" / "hybrid.json").read_text(encoding="utf-8"))
    bad = []
    for s in d["scenes"]:
        beats = s.get("beats") or []
        says = " ".join(b.get("say", "") for b in beats)
        for key in ("rows", "items"):
            for r in s.get(key) or []:
                if isinstance(r, dict) and r.get("t") and r["t"] not in says:
                    bad.append((s["id"], s["type"], key, r["t"]))
        for k, b in enumerate(beats):
            at = b.get("at")
            for v in (at.values() if isinstance(at, dict) else [at] if isinstance(at, str) else []):
                if v and v not in b.get("say", ""):
                    bad.append((s["id"], s["type"], f"beat{k}.at", v))
            for m in b.get("motion") or []:
                if m.get("t") and m["t"] not in b.get("say", ""):
                    bad.append((s["id"], s["type"], f"beat{k}.motion", m["t"]))
            sh = b.get("shot")
            for it in ([sh] if isinstance(sh, dict) else sh if isinstance(sh, list) else []):
                if isinstance(it, dict) and it.get("at") and it["at"] not in b.get("say", ""):
                    bad.append((s["id"], s["type"], f"beat{k}.shot.at", it["at"]))
    return bad


if __name__ == "__main__":
    bad = audit(Path(sys.argv[1]))
    for sid, typ, where, w in bad:
        print(f"⚠️ 장면 {sid} ({typ}) {where}: '{w}' 가 내레이션에 없음 — 실제로 말하는 낱말로 고치세요")
    print(f"[cue-audit] 없는 낱말 {len(bad)}개")
    sys.exit(1 if bad else 0)
