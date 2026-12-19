"""원음 구간 검사 — 올리기 전에 05_edit/bites.json 의 원음 구간을 본다.

목표 (2026-12-18 사용자, 오라클 편: "영어자막이 없고 발언중 자료화면만 띄우는 것이 아니라 설명을",
"그래픽을 넣건해서 설명이나 정리를"): 원음 구간에서 시청자가 영어 원문과 번역을 함께 읽고,
그 발언의 요점·숫자를 그래픽으로 본다.
완료 조건: 원음 구간의 자막 줄마다 영어 원문이 한글 위에 있고({\\fs34...}영어\\N{\\r}한글),
구간마다 G17 요점 그래픽(제목·가운데 칸·라벨 3·설명 3)이 bites.json 에 적혀 있다.
시장 채널 2026-12-18 이후 편은 bites.json 이 있어야 한다(원음이 없으면 "bites": []).
기준 원본: video-workflow-lab `orchestration/market_captions.py bites` (같은 규칙).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

BILINGUAL = re.compile(r"^\{\\fs34\\c&H00D8D8D8&\\b0\}[^{}\\]+\\N\{\\r\}[^{}\\]+$")
SINCE = "20261218"


def _sec(v) -> float:
    if isinstance(v, str):
        h, m, s = v.split(":")
        return int(h) * 3600 + int(m) * 60 + float(s)
    return float(v)


def required(project: Path) -> bool:
    ey = project / "edit.yaml"
    return (project.name[:8] >= SINCE and ey.exists()
            and re.search(r"^channel:\s*ch-market-daily\s*$", ey.read_text(encoding="utf-8-sig"), re.M) is not None)


def problems(project: Path) -> list[str]:
    project = Path(project)
    edt = project / "05_edit"
    man, ass = edt / "bites.json", edt / "subs.ass"
    if not man.exists():
        return ["05_edit/bites.json 이 없습니다 — 원음 구간과 G17 요점 그래픽을 적습니다(원음이 없으면 \"bites\": [])"] if required(project) else []
    spans = json.loads(man.read_text(encoding="utf-8-sig")).get("bites")
    if spans is None:
        return ["bites.json 에 \"bites\" 목록이 없습니다"]
    rows = []
    if ass.exists():
        for n, l in enumerate((x for x in ass.read_text(encoding="utf-8-sig").splitlines() if x.startswith("Dialogue:")), 1):
            r = l.split(",", 9)
            rows.append((n, _sec(r[1]), _sec(r[2]), r[9].strip()))
    out = []
    for b in spans:
        name, a, z = b.get("id", "?"), _sec(b["start"]), _sec(b["end"])
        inside = [r for r in rows if min(z, r[2]) - max(a, r[1]) > (r[2] - r[1]) / 2]
        if not inside:
            out.append(f"{name}: 원음 구간에 자막 줄이 없습니다")
        out += [f"{name} {n}번 줄: 영어 원문 줄이 없습니다 ({t[:20]})" for n, _, _, t in inside if not BILINGUAL.match(t)]
        g = b.get("graphic") or {}
        if g.get("kind") != "G17":
            out.append(f"{name}: 원음 구간 그래픽이 G17(작은 원본 + 요점 세 칸)이 아닙니다")
        if not all(str(g.get(k, "")).strip() for k in ("title", "hub")) or any(
                len(g.get(k, [])) != 3 or not all(str(x).strip() for x in g.get(k, [])) for k in ("labels", "notes")):
            out.append(f"{name}: 그래픽 제목·가운데 칸·세 칸 라벨과 설명이 다 차지 않았습니다")
    return out


def check(project: Path) -> None:
    bad = problems(project)
    if bad:
        raise SystemExit(f"[원음 구간] {project}: {len(bad)}곳\n" + "\n".join(bad[:15]))


if __name__ == "__main__":
    for p in sys.argv[1:]:
        check(Path(p))
        print(f"{p}: 원음 구간 통과")
