"""정기 루틴에서 Fable 은 최종 검수 한 번만 — config/local_routines.yaml
2026-12-12 사용자: 「제가 분명 페이블은 최종검수1번이라 했거든요」"""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CFG = yaml.safe_load((ROOT / "config" / "local_routines.yaml").read_text(encoding="utf-8"))


def _jobs():
    jobs = CFG.get("jobs") if isinstance(CFG, dict) and "jobs" in CFG else CFG
    return jobs.items() if isinstance(jobs, dict) else [(j.get("name"), j) for j in jobs]


def test_fable_only_once_as_final_review():
    seen = 0
    for name, job in _jobs():
        steps = (job or {}).get("steps") or []
        fable = [s for s in steps if "fable" in str(s.get("model", ""))]
        if not fable:
            continue
        seen += 1
        assert len(fable) == 1, f"{name}: Fable 단계 {len(fable)}개"
        f = fable[0]
        assert f.get("name") == "final" and str(f.get("prompt", "")).endswith("deep-watch-final.md"), name
        names = [s.get("name") for s in steps]
        i = names.index("final")
        assert "review" in names[:i] and "upload" in names[i + 1:], f"{name}: 순서 {names}"
        for s in steps:
            if s is not f:
                assert "fable" not in str(s.get("model", "")), name
    assert seen >= 1


def test_step_prompts_exist():
    for name, job in _jobs():
        for s in (job or {}).get("steps") or []:
            p = s.get("prompt")
            if p:
                assert (ROOT / p).exists() or (ROOT / "config" / p).exists() or (ROOT / "config" / "local_routines" / p).exists(), f"{name}: {p}"
