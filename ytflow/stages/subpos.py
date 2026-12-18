"""자막 한 자리 검사 — 올리기 전에 05_edit/subs.ass 의 줄이 모두 같은 높이에 서는지 본다.

목표: 자막 줄이 영상 내내 같은 자리에 선다 (2026-12-18 사용자: "Skydive영상 자막위치가 자꾸 바뀌는데").
완료 조건: 같은 스타일의 다음 줄이 앞 줄이 끝난 뒤에 시작하고(겹침 0초), 줄마다 위치 태그(\\pos·\\move·\\an)와
줄별 세로 여백이 없다. 겹친 줄은 libass 가 위로 올려 그 줄 내내 약 80px 높게 보인다.
고치기: python -m ytflow.stages.subpos fix 05_edit/subs.ass (겹친 끝 시각을 다음 시작으로 당김)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

MOVE = re.compile(r"\\(pos|move|an?\d|org)\b|\\a\d")


def _cs(stamp: str) -> int:
    h, m, s = stamp.split(":")
    sec, _, frac = s.partition(".")
    return (int(h) * 3600 + int(m) * 60 + int(sec)) * 100 + int((frac + "00")[:2])


def _stamp(cs: int) -> str:
    s, c = divmod(cs, 100)
    return f"{s // 3600}:{s // 60 % 60:02}:{s % 60:02}.{c:02}"


def _rows(lines: list[str]):
    return [(i, l.split(",", 9)) for i, l in enumerate(lines) if l.startswith("Dialogue:")]


def problems(path: Path) -> list[str]:
    lines = Path(path).read_text(encoding="utf-8-sig").splitlines()
    out, last = [], {}
    for n, (_, r) in enumerate(_rows(lines), 1):
        start, end, style = _cs(r[1]), _cs(r[2]), r[3]
        if MOVE.search(r[9]) or r[7].strip() not in ("0", "0000", ""):
            out.append(f"{n}번 줄: 줄마다 위치를 바꾸는 태그·세로 여백 ({r[9][:30]})")
        if style in last and start < last[style]:
            out.append(f"{n}번 줄: 앞 줄과 {(last[style] - start) / 100:.2f}초 겹쳐 위로 밀림 ({r[1]})")
        last[style] = max(last.get(style, 0), end)
    return out


def check(path: Path) -> None:
    bad = problems(path)
    if bad:
        raise SystemExit(f"[자막 한 자리] {path}: {len(bad)}곳\n" + "\n".join(bad[:15])
                         + f"\n고치기: python -m ytflow.stages.subpos fix {path}")


def fix(path: Path) -> int:
    path = Path(path)
    raw = path.read_bytes()
    nl = "\r\n" if b"\r\n" in raw else "\n"
    lines = raw.decode("utf-8-sig").splitlines()
    rows, moved = _rows(lines), 0
    for k, (i, r) in enumerate(rows):
        nxt = next((x for _, x in rows[k + 1:] if x[3] == r[3]), None)
        if nxt and _cs(nxt[1]) < _cs(r[2]):
            if _cs(nxt[1]) <= _cs(r[1]):
                raise SystemExit(f"[자막 한 자리] {r[1]} 줄과 다음 줄의 시작이 같거나 거꾸로 — 큐를 다시 나누기")
            r[2] = _stamp(_cs(nxt[1]))
            lines[i] = ",".join(r)
            moved += 1
    path.write_bytes((b"\xef\xbb\xbf" if raw.startswith(b"\xef\xbb\xbf") else b"") + (nl.join(lines) + nl).encode("utf8"))
    return moved


if __name__ == "__main__":
    act, *files = sys.argv[1:] or ["check"]
    for f in files:
        if act == "fix":
            print(f"{f}: 겹친 줄 {fix(Path(f))}곳 고침")
        check(Path(f))
        print(f"{f}: 자막 한 자리 통과")
