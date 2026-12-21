#!/usr/bin/env python3
"""세션·정기 루틴 시작 때 최신 main 인지 확인 (2026-12-11: PC 매뉴얼이 v34 였음, origin/main 은 v192).

  python scripts/fresh_check.py          → 최신이면 한 줄, 아니면 ⚠️ 와 고치는 법 (종료 코드 0 — SessionStart 훅이 멈추지 않게)
  python scripts/fresh_check.py --strict → 최신이 아니거나 확인 못 하면 종료 코드 1 (정기 루틴이 시작 전에 부름 → 멈춤)
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def git(*a, t=40):
    try:
        r = subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=t)
        return r.returncode, (r.stdout or "").strip()
    except Exception as e:  # noqa: BLE001
        return 1, str(e)


def main() -> int:
    strict = "--strict" in sys.argv
    c, _ = git("fetch", "-q", "origin", "main")
    if c != 0:
        print("⚠️ origin/main 을 받지 못해 최신인지 확인 못 함 (네트워크?)")
        return 1 if strict else 0
    _, local = git("show", "HEAD:manual/VERSION")
    _, remote = git("show", "origin/main:manual/VERSION")
    _, behind = git("rev-list", "--count", "HEAD..origin/main", "--", "manual", "skills", "ytflow", "styles", "channels", "skins", "config", "prompts",
                    # 정기 검토 장부는 기준이 아님 (ytflow/stages/gate.py BOOKKEEPING 과 같게)
                    ":(exclude)manual/audit.json", ":(exclude)manual/audit.md", ":(exclude)manual/graph.json", ":(exclude)manual/contradictions.yaml")
    if local.strip() != remote.strip() or (behind.isdigit() and int(behind) > 0):
        print(f"⚠️ 낡은 기준입니다: 이 폴더 매뉴얼 v{local.strip()} · origin/main v{remote.strip()} (기준 파일 {behind}커밋 뒤처짐).\n"
              "   제작·판단·편집을 시작하지 말고 먼저:  git merge origin/main   (사용자가 허락한 경우만 YTFLOW_ALLOW_STALE=1)")
        return 1 if strict else 0
    print(f"✅ 최신 main 입니다 (매뉴얼 v{local.strip()})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
