#!/usr/bin/env python
"""목적 지향 검사 — 지시문의 피드백 줄이 '하지 말 것'이 아니라 '할 일 + 완료 조건'으로 적혔는지.

사용자 말(2026-12-12): 「피드백도 실수위주가 아니라 무얼 해야하는지 목적지향적으로 하세요
하지말라했다 x 뭘 해야한다 완료조건을 적으시구요 목적지향적이 아닌 피드백 다 수정하세요」

검사 대상: 에이전트가 지시로 읽는 곳 — AGENTS.md CLAUDE.md DESIGN.md manual/README.md manual/templates/
          skills/ prompts/ config/local_routines/ config/cloud_routines/ .claude/agents/
찾는 것: '~하지 않습니다·~하지 말 것·금지·~지 마세요' 처럼 할 일 대신 하지 말 것만 적은 줄.
         따옴표 안(사용자 원문 인용)과 `코드` 는 빼고 본다 — 사용자 말은 바꾸지 않는다.

  python scripts/goal_check.py            # 목록과 개수, 있으면 종료 코드 1
  python scripts/goal_check.py --quiet    # 개수만
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TARGETS = [
    "AGENTS.md", "CLAUDE.md", "DESIGN.md", "manual/README.md", "manual/templates",
    "skills", "prompts", "config/local_routines", "config/cloud_routines", ".claude/agents",
]
SUFFIX = {".md", ".yaml", ".yml", ".txt"}
SKIP_PARTS = {"work", "node_modules", ".git"}

NEG = re.compile(r"하지\s*않|하지\s*말|하지\s*마|지\s*마세요|말\s*것|금지|않습니다|않는다|않음(?![가-힣])|안\s*됨")
QUOTED = re.compile(r'"[^"\n]*"|“[^”\n]*”|「[^」\n]*」|`[^`\n]*`')


def iter_files():
    for t in TARGETS:
        p = ROOT / t
        if p.is_file():
            yield p
        elif p.is_dir():
            for f in sorted(p.rglob("*")):
                if f.is_file() and f.suffix in SUFFIX and not (set(f.parts) & SKIP_PARTS):
                    yield f


def scan() -> list[tuple[str, int, str]]:
    out: list[tuple[str, int, str]] = []
    for f in iter_files():
        rel = f.relative_to(ROOT).as_posix()
        try:
            lines = f.read_text(encoding="utf-8").splitlines()
        except Exception:
            continue
        for i, line in enumerate(lines, 1):
            m = NEG.search(QUOTED.sub("", line))
            if m:
                out.append((rel, i, m.group(0)))
    return out


def main() -> int:
    hits = scan()
    if "--quiet" not in sys.argv:
        for rel, i, s in hits:
            print(f"{rel}:{i}: '{s}' — 할 일 + 완료 조건으로 다시 쓰기")
    print(f"하지 말 것만 적은 줄 {len(hits)}건" if hits else "하지 말 것만 적은 줄 0건")
    return 1 if hits else 0


if __name__ == "__main__":
    raise SystemExit(main())
