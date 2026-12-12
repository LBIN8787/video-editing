"""화면이 DESIGN.md 와 같은지 렌더 전에 대조한다 (성적표 `design-lock`, MUST).

2026-12-12 사용자: "기존영상과 디자인부터 다른데… 챕터별 디자인·그래픽도 다르고",
"디자인.md가 잘못된건가요? 어떻게 매번 달라져요".

기준은 DESIGN.md 하나다. 이 모듈은 DESIGN.md 를 읽어
  - 장면 사전 표(`## 3.`)의 `type` + DESIGN.md 가 정한 시작 틀(`manual/templates/market-analysis.hybrid.json`)의 `type`
를 쓸 수 있는 장면 종류로 삼고, hybrid.json 을 장면마다 대조한다.

통과 조건 (problems() 가 빈 목록):
  1. 장면 `type` 이 위 집합에 있다 — 아니면 `02_script/design_exceptions.md` 에 `type: <이름>` 줄(사용자 말과 함께)이 있다.
  2. 장면 어디에도 색 코드(#RRGGBB·rgb())와 글꼴·css·style 키가 없다 — 색·글꼴은 엔진 몫.
  3. `skin` 은 정리 판(checklist·compare·bars)에만, 값은 DESIGN.md 가 정한 것(dark-doc)만.
  4. 장 표지(chapter)는 `look`·`bg` 가 photo 이고 `bg_src` 가 있다.
  5. 끝 화면(outro)은 title·sub(와 시작 틀에 있는 공통 키)만 쓴다.
  6. 편 전체 `zoom` 은 "off", 편 전체에 skin·theme·글꼴 덮어쓰기가 없다.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DESIGN = ROOT / "DESIGN.md"
TEMPLATE = ROOT / "manual" / "templates" / "market-analysis.hybrid.json"

SUMMARY_TYPES = {"checklist", "compare", "bars"}          # DESIGN.md 디자인 토큰 '정리 판'
STYLE_KEYS = {"font", "font_family", "fontFamily", "fonts", "css", "style", "theme"}
SPEC_FORBIDDEN = {"skin", "theme", "font", "font_family", "css", "style", "bg_mode", "calm"}
COMMON_KEYS = {"id", "type", "beats", "decide", "_from", "_role", "_comment"}
OUTRO_META = {"chapter", "dur", "num", "label"}   # 끝 화면의 위치·시간 표시(화면 모양 아님)
HEX = re.compile(r"(?<![0-9A-Za-z&])#[0-9A-Fa-f]{6}\b|\brgba?\s*\(")
BACKTICK = re.compile(r"`([a-z0-9_]+)`")


def _design_text(design: Path = DESIGN) -> str:
    return design.read_text(encoding="utf-8")


def allowed_types(design: Path = DESIGN, template: Path = TEMPLATE) -> set[str]:
    """DESIGN.md 장면 사전 표의 둘째 칸 `type` + 시작 틀의 장면 종류."""
    text = _design_text(design)
    sec = re.split(r"^## ", text, flags=re.M)
    table = next((s for s in sec if s.startswith("3.")), "")
    out: set[str] = set()
    for line in table.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.lstrip().startswith("|") and len(cells) >= 2 and not set(cells[1]) <= set("-: "):
            cell = cells[1]
            while True:                      # 괄호 안 설명(필드 이름)은 빼고 장면 종류만
                cut = re.sub(r"\([^()]*\)", "", cell)
                if cut == cell:
                    break
                cell = cut
            out.update(BACKTICK.findall(cell))
    out.discard("type")
    if template.exists():
        tpl = json.loads(template.read_text(encoding="utf-8"))
        out.update(s.get("type") for s in tpl.get("scenes") or [] if s.get("type"))
    return out


def allowed_skins(design: Path = DESIGN) -> set[str]:
    return set(re.findall(r'"skin":\s*"([a-z0-9-]+)"', _design_text(design))) or {"dark-doc"}


def outro_keys(template: Path = TEMPLATE) -> set[str]:
    keys = {"title", "sub"} | COMMON_KEYS | OUTRO_META
    if template.exists():
        tpl = json.loads(template.read_text(encoding="utf-8"))
        for s in tpl.get("scenes") or []:
            if s.get("type") == "outro":
                keys |= set(s)
    return keys


def exception_types(project_dir: Path) -> set[str]:
    p = project_dir / "02_script" / "design_exceptions.md"
    if not p.exists():
        return set()
    return set(re.findall(r"^\s*-?\s*type:\s*([a-z0-9_]+)", p.read_text(encoding="utf-8"), flags=re.M))


def _walk(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield path + "." + str(k), k, v
            yield from _walk(v, path + "." + str(k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from _walk(v, f"{path}[{i}]")


def problems(spec: dict, project_dir: Path | None = None,
             design: Path = DESIGN, template: Path = TEMPLATE) -> list[str]:
    types = allowed_types(design, template)
    if project_dir is not None:
        types |= exception_types(project_dir)
    skins = allowed_skins(design)
    okeys = outro_keys(template)
    out: list[str] = []

    if "zoom" in spec and spec.get("zoom") != "off":
        out.append(f"편 전체 zoom={spec.get('zoom')!r} — DESIGN.md 는 \"off\"")
    for k in sorted(SPEC_FORBIDDEN & set(spec)):
        out.append(f"편 전체 '{k}' 덮어쓰기 — 디자인은 엔진 몫")

    for sc in spec.get("scenes") or []:
        sid = f"#{sc.get('id', '?')}:{sc.get('type')}"
        t = sc.get("type")
        if t not in types:
            out.append(f"{sid} 장면 종류가 DESIGN.md 장면 사전·시작 틀에 없음")
        for p, k, v in _walk(sc):
            if k in STYLE_KEYS:
                out.append(f"{sid} {p} — 글꼴·스타일 키")
            if isinstance(v, str) and HEX.search(v) and k not in ("src", "url", "bg_src"):
                out.append(f"{sid} {p}={v[:20]!r} — 색 코드")
        if "skin" in sc:
            if t not in SUMMARY_TYPES:
                out.append(f"{sid} skin 은 정리 판(checklist·compare·bars)에만")
            elif sc.get("skin") not in skins:
                out.append(f"{sid} skin={sc.get('skin')!r} — DESIGN.md 는 {sorted(skins)}")
        if t == "chapter":
            if sc.get("look") != "photo" or sc.get("bg") != "photo" or not sc.get("bg_src"):
                out.append(f"{sid} 장 표지는 look/bg: photo + bg_src (지금 look={sc.get('look')!r} bg={sc.get('bg')!r} bg_src={'있음' if sc.get('bg_src') else '없음'})")
        if t == "outro":
            extra = sorted(set(sc) - okeys)
            if extra:
                out.append(f"{sid} 끝 화면은 title·sub 만 — 더 있는 키 {extra}")
    return out


def check_project(project_dir: Path) -> list[str]:
    p = project_dir / "02_script" / "hybrid.json"
    if not p.exists():
        return []
    return problems(json.loads(p.read_text(encoding="utf-8")), project_dir)
