"""검수 묶음 — Fable·Opus 검수자에게 대본 전체 대신 '바뀐 장면'만 보낸다 (2026-12-01 사용자: 렌더 토큰 최적화).

왜: 검수 한 번에 hybrid.json·factsheet.md 전체를 다시 읽으면 13만~16만 토큰 — 바뀐 곳은 몇 장면뿐.
어떻게: 지난 검수 때 찍어 둔 대본(02_script/review_base.json)과 지금 대본을 장면 제목·종류로 맞대어
  바뀐·새·빠진 장면만 내레이션 전/후와 화면 글자를 적고, 그 장면의 숫자가 나오는 팩트시트 줄만 붙인다.
  앞뒤 장면은 제목과 첫 문장만(흐름 확인용).

    python -m ytflow review-packet <프로젝트>          # → 02_script/review_packet.md (바뀐 것만)
    python -m ytflow review-packet <프로젝트> --mark   # 검수가 끝나면: 지금 대본을 다음 비교 기준으로 찍기
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from ..project import Project

NUM = re.compile(r"\d[\d,.]*\s*(?:%|억|조|배|년|달러|곳|명)")


def _key(sc: dict) -> str:
    return f'{sc.get("type")}|{sc.get("title") or sc.get("who") or ""}'


def _keys(scenes: list[dict]) -> list[str]:
    """같은 사람의 원본이 두 번 나오면(황·나델라·베니오프) 몇 번째인지까지 붙여 구분 — 원본 첫 구절로."""
    out = []
    for s in scenes:
        k = _key(s)
        if s.get("type") == "bite":
            clip = next((v for v in s.values() if isinstance(v, dict) and "cuts" in v), {})
            k += "|" + ((clip.get("cuts") or [{}])[0].get("find", "")[:30])
        out.append(k)
    return out


def _text(sc: dict) -> dict:
    """장면에서 검수할 글: 내레이션 박자, 원본 번역, 화면 글자(카드·표·목록)."""
    out = {"say": [b.get("say", "") for b in sc.get("beats", [])], "screen": []}
    for v in sc.values():
        if isinstance(v, dict) and "cuts" in v:
            out["bite"] = [c.get("ko", "") for c in v["cuts"]]
    for el in (sc.get("els") or {}).values():
        if isinstance(el, dict):
            out["screen"] += [str(el[k]) for k in ("label", "value", "text") if el.get(k)]
    for r in sc.get("rows") or []:
        out["screen"].append(" · ".join(str(r.get(k, "")) for k in ("label", "a", "b") if r.get(k)))
    for side in ("left", "right"):
        if isinstance(sc.get(side), dict):
            out["screen"].append(f'{side}: {sc[side].get("value", "")} — {sc[side].get("label", "")}')
    if sc.get("label"):
        out["screen"].append("출처 줄: " + sc["label"])
    return out


def _facts(texts: list[str], factsheet: Path, limit: int = 12) -> list[str]:
    if not factsheet.exists():
        return []
    nums = {re.sub(r"\s", "", m) for t in texts for m in NUM.findall(t)}
    rows = [ln.strip() for ln in factsheet.read_text(encoding="utf-8").splitlines() if ln.startswith("|")]
    hit = [r for r in rows if any(n in re.sub(r"\s", "", r) for n in nums)]
    return hit[:limit]


def build(pr: Project, mark: bool = False) -> Path:
    sdir = pr.dir("script")
    cur = json.loads((sdir / "hybrid.json").read_text(encoding="utf-8"))
    base_p = sdir / "review_base.json"
    if mark:
        base_p.write_text(json.dumps(cur, ensure_ascii=False), encoding="utf-8")
        print(f"[review-packet] 지금 대본을 다음 비교 기준으로 찍음 → {base_p.name}")
        return base_p
    base = json.loads(base_p.read_text(encoding="utf-8")) if base_p.exists() else {"scenes": []}
    old = dict(zip(_keys(base.get("scenes", [])), base.get("scenes", [])))
    scenes = cur.get("scenes", [])
    keys = _keys(scenes)
    changed, new = [], []
    for i, s in enumerate(scenes):
        o = old.get(keys[i])
        if o is None:
            new.append(i)
        elif _text(o) != _text(s):
            changed.append(i)
    gone = [k for k in old if k not in set(keys)]
    oldorder = [k for k in old if k in set(keys)]
    neworder = [k for k in keys if k in old]
    moved = [i for i, k in enumerate(keys) if k in old and oldorder.index(k) != neworder.index(k) and i not in changed + new]
    L = [f"# 검수 묶음 — {pr.path.name}", "",
         f"기준: {'review_base.json (지난 검수)' if base_p.exists() else '없음 — 처음 검수라 전체'} · 장면 {len(scenes)}개 중 바뀜 {len(changed)} · 새로 {len(new)} · 빠짐 {len(gone)} · 자리만 옮김 {len(moved)}",
         "제목 줄: 대본 전체 흐름(장면 번호 · 종류 · 제목 · 첫 문장) — 바뀐 장면 앞뒤 확인용", ""]
    for i, s in enumerate(scenes):
        mk = "★" if i in changed else "＋" if i in new else "↕" if i in moved else " "
        first = (s.get("beats") or [{}])[0].get("say", "")[:40]
        L.append(f"- {mk} #{i + 1} {s.get('type')} · {(s.get('title') or s.get('who') or '')[:36]} · {first}")
    if gone:
        L += ["", "## 빠진 장면", *[f"- {g}" for g in gone]]
    texts = []
    for i in changed + new:
        s = scenes[i]
        t, o = _text(s), _text(old[keys[i]]) if i in changed else None
        L += ["", f"## {'★ 바뀜' if o else '＋ 새로'} #{i + 1} {s.get('type')} — {s.get('title') or s.get('who') or ''}"]
        for part in ("bite", "say", "screen"):
            if not t.get(part):
                continue
            L.append(f"**{ {'bite': '원본 번역', 'say': '내레이션', 'screen': '화면 글자'}[part] }**")
            before = (o or {}).get(part) or []
            for j, line in enumerate(t[part]):
                was = before[j] if j < len(before) else None
                L.append(f"- {line}" + (f"\n  - (전) {was}" if o and was is not None and was != line else ""))
            texts += t[part]
    facts = _facts(texts, pr.dir("research") / "factsheet.md")
    if facts:
        L += ["", "## 바뀐 장면의 숫자가 나오는 팩트시트 줄", *facts]
    out = sdir / "review_packet.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"[review-packet] {out} · 바뀜 {len(changed)} · 새로 {len(new)} · 빠짐 {len(gone)} · {len(out.read_text(encoding='utf-8'))}자"
          + ("" if base_p.exists() else " (기준 없음 — 검수가 끝나면 --mark)"))
    return out
