"""렌더·검사 전에 막는 곳 두 가지 (2026-12-04 사용자: "매뉴얼에 적힌 내용임에도 지켜지지 않고 영상이 일관성이 없다").

1. 최신 기준 — 이 브랜치가 origin/main 의 기준 파일(manual·skills·ytflow·styles·channels)보다 뒤처져 있으면 멈춤.
   왜: 낡은 작업 폴더에서 시작한 세션이 몇 주 전 기준으로 영상을 만들었다(v34 폴더에서 v183 기준을 모름).
2. 렌더 전 check — hybrid 렌더 전에 `check --upto G5` 를 돌려 MUST 가 하나라도 실패하면 렌더하지 않음.
   왜: MUST 검사가 있어도 세션이 check 를 부르지 않으면 그대로 지나갔다.

끄기 (사용자가 허락한 경우만): YTFLOW_ALLOW_STALE=1 · `hybrid --skip-check "이유"` (이유는 05_edit/check_skipped.md 에 남음).
"""
from __future__ import annotations

import os
import subprocess
from datetime import datetime
from pathlib import Path

from .. import config

RULE_PATHS = ["manual", "skills", "ytflow", "styles", "channels", "skins"]
# 매일 밤 정기 검토가 쓰는 기록 파일 — 기준이 아니라 장부라 뒤처짐으로 세지 않음
# (2026-12-21: 심층 제작 도중 정기 검토 커밋 하나로 렌더가 끝난 편이 인계 전에 멈춤)
BOOKKEEPING = [":(exclude)manual/audit.json", ":(exclude)manual/audit.md",
               ":(exclude)manual/graph.json", ":(exclude)manual/contradictions.yaml"]


def _git(*a: str, timeout: int = 30) -> tuple[int, str]:
    try:
        r = subprocess.run(["git", *a], cwd=config.ROOT, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=timeout)
        return r.returncode, (r.stdout or "").strip()
    except Exception as e:  # noqa: BLE001
        return 1, str(e)


def ensure_fresh(what: str) -> None:
    """origin/main 의 기준 파일이 이 브랜치에 다 들어와 있는지. 아니면 SystemExit."""
    if os.environ.get("YTFLOW_ALLOW_STALE", "") not in ("", "0"):
        return
    if _git("rev-parse", "--is-inside-work-tree")[0] != 0:
        return
    _git("fetch", "-q", "origin", "main", timeout=60)   # 네트워크가 막혀도 마지막으로 받은 origin/main 으로 판단
    code, out = _git("rev-list", "--count", "HEAD..origin/main", "--", *RULE_PATHS, *BOOKKEEPING)
    if code != 0 or not out.isdigit() or int(out) == 0:
        return
    _, files = _git("diff", "--stat=100", "HEAD...origin/main", "--", *RULE_PATHS, *BOOKKEEPING)
    last = files.splitlines()[-1] if files else ""
    raise SystemExit(
        f"[gate] {what} 멈춤: 이 브랜치가 main 의 기준(매뉴얼·스킬·엔진)보다 {out}개 커밋 뒤처져 있습니다 ({last}).\n"
        f"        낡은 기준으로 만들면 지난 피드백이 되살아납니다. 먼저: git merge origin/main\n"
        f"        (사용자가 허락한 경우만 YTFLOW_ALLOW_STALE=1)")


def check_before_render(project_path: Path, skip_reason: str = "") -> None:
    """hybrid 렌더 전 check --upto G5. MUST 실패면 SystemExit."""
    from . import checklist, standing
    standing.require_d2(project_path, "렌더")   # 12-11: D2 사용자 승인 기록 없이 렌더하지 않음
    R = checklist.run(project_path, "G5")
    checklist.write(project_path, R)
    bad = R.must_fail()
    if not bad:
        return
    lines = [f"  - [{r['gate']}] {r['item']}" + (f" — {r['detail'][:160]}" if r["detail"] else "") for r in bad]
    if skip_reason:
        out = project_path / "05_edit" / "check_skipped.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open("a", encoding="utf-8") as f:
            f.write(f"\n## {datetime.now():%Y-%m-%d %H:%M} — check 건너뜀: {skip_reason}\n" + "\n".join(lines) + "\n")
        print(f"[gate] MUST {len(bad)}개 실패지만 --skip-check 로 렌더 (이유 기록 → {out})")
        return
    raise SystemExit("[gate] 렌더 멈춤: MUST 검사 실패 (05_edit/checklist.md)\n" + "\n".join(lines) +
                     "\n        고친 뒤 다시 렌더하세요. 사용자가 허락한 경우만 --skip-check \"이유\"")
