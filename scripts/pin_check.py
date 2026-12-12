#!/usr/bin/env python
"""고정 참조 검사 — 지시문이 '특정 버전·절 번호·없는 문서'를 가리키면 실패.

사용자 말(2026-12-11): 「무언가를 지정해서 이걸 참조해야 하는건 안좋은 것 같습니다」
- 에이전트는 항상 최신 main 의 AGENTS.md → manual/README.md 를 따른다. 버전·절 번호로 고정해 가리키지 않는다.
- 규칙은 매뉴얼 한 곳에만 둔다. 지시문(루틴·스킬·프롬프트)은 규칙을 베끼지 않고 그 이름으로 가리킨다.

검사 대상(에이전트가 지시로 읽는 곳): AGENTS.md CLAUDE.md skills/ prompts/ config/local_routines/ channels/(README·channel.yaml) styles/(*.md)
제외(기록): manual/ 의 이력·기록 파일 docs/ projects/ inbox/ scripts/ episodes.md CHANGELOG — 지난 일의 근거라 지우지 않는다.

  python scripts/pin_check.py            # 목록과 개수, 있으면 종료 코드 1
  python scripts/pin_check.py --quiet    # 개수만
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TARGETS = [
    "AGENTS.md", "CLAUDE.md", "skills", "prompts", "config/local_routines",
    "channels", "styles", "manual/README.md", "manual/templates",
    # 2026-12-12 추가: 루틴 설정·클라우드 루틴·에이전트 정의도 지시문 ("manual/11 §1-1"·fable.md "§5" 가 여기 남아 있었음)
    "DESIGN.md", "config/local_routines.yaml", "config/cloud_routines", ".claude/agents",
]
AGENT_DIR = ".claude/agents"   # .claude 는 복사본이라 건너뛰지만, 에이전트 정의는 원본
SUFFIX = {".md", ".yaml", ".yml", ".txt"}
SKIP_NAMES = {"episodes.md", "queue.md"}
SKIP_PARTS = {".claude", ".agents", "work", "node_modules", ".git"}

# 1) 지워졌거나 없는 매뉴얼 문서를 가리킴 (manual/09-market-daily.md, manual/19 §10 …)
RE_MANUAL_PATH = re.compile(r"manual/([0-9]{2}[-\w]*(?:\.md)?)")
# 2) 매뉴얼 버전으로 고정 (매뉴얼 v191, README.md(v193), (v184 압축판) …)
RE_VERSION_PIN = re.compile(r"(?:매뉴얼|README(?:\.md)?|manual)\s*\(?\s*v\s?\d{2,3}\b|\(v1\d{2}[^)]*\)")
# 1-2) 없는 템플릿 파일을 가리킴 (manual/templates/process-notes.md …)
RE_TEMPLATE_PATH = re.compile(r"manual/templates/([\w.\-]+\.(?:md|json|ya?ml))")
# 3) 절 번호로 고정 (§2-1 · 09 §5 · manual/README.md §6)
RE_SECTION_PIN = re.compile(r"(?:manual/[\w./\-]+|README(?:\.md)?|템플릿|매뉴얼|\b\d{2})\s*§\s?\d+(?:-\d+)*|§\s?\d+(?:-\d+){1,2}")


def iter_files():
    for t in TARGETS:
        p = ROOT / t
        if p.is_file():
            yield p
        elif p.is_dir():
            for f in sorted(p.rglob("*")):
                rel = f.relative_to(ROOT).as_posix()
                skip = set(f.relative_to(ROOT).parts) & SKIP_PARTS
                if t == AGENT_DIR:
                    skip = set()
                suffix_ok = f.suffix in SUFFIX or (f.suffix == ".json" and rel.startswith("manual/templates/"))   # 시작 틀도 세션이 복사해 읽음
                if f.is_file() and suffix_ok and f.name not in SKIP_NAMES and not skip:
                    # channels/ 는 지시문(README·channel.yaml·brands.yaml)만. ops/·reviews 같은 기록은 지난 일의 근거라 제외
                    if rel.startswith("channels/") and f.name not in {"README.md", "channel.yaml", "brands.yaml"}:
                        continue
                    yield f


def scan() -> list[tuple[str, int, str, str]]:
    out: list[tuple[str, int, str, str]] = []
    for f in iter_files():
        rel = f.relative_to(ROOT).as_posix()
        try:
            lines = f.read_text(encoding="utf-8").splitlines()
        except Exception:
            continue
        for i, line in enumerate(lines, 1):
            for m in RE_MANUAL_PATH.finditer(line):
                name = m.group(1)
                if not (ROOT / "manual" / name).exists() and not (ROOT / "manual" / (name + ".md")).exists():
                    out.append((rel, i, "없는 문서", m.group(0)))
            for m in RE_TEMPLATE_PATH.finditer(line):
                if not (ROOT / "manual" / "templates" / m.group(1)).exists():
                    out.append((rel, i, "없는 문서", m.group(0)))
            for m in RE_VERSION_PIN.finditer(line):
                out.append((rel, i, "버전 고정", m.group(0)))
            for m in RE_SECTION_PIN.finditer(line):
                out.append((rel, i, "절 번호", m.group(0)))
    return out


def main() -> int:
    quiet = "--quiet" in sys.argv
    hits = scan()
    by_kind: dict[str, int] = {}
    for _, _, k, _ in hits:
        by_kind[k] = by_kind.get(k, 0) + 1
    if not quiet:
        for rel, i, k, s in hits:
            print(f"{rel}:{i}: [{k}] {s}")
    print(f"고정 참조 {len(hits)}건 — " + ", ".join(f"{k} {n}" for k, n in sorted(by_kind.items())) if hits else "고정 참조 0건")
    return 1 if hits else 0


if __name__ == "__main__":
    raise SystemExit(main())
