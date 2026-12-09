"""설명 무대 — 원리를 글·숫자 대신 '한 무대 위에서 바뀌는 물체'로 (docs/51, 벤치마크 docs/31).

월텍남 모션그래픽 벤치마크에서 반복해 쓰인 세 가지 문법을 하이브리드 장면으로 옮긴다.
한 장면 = 한 무대. 앞 박자에 나온 물체·기준선은 남기고, 대사의 동사에 맞춰 다음 요소만 바뀐다.

- afterline  사건 이후 누적  : 시간선 위 사건 표식(금지·날짜) → '이후' 구간이 붉게 열림 → 카드가 하나씩 쌓임 → 수량 문구
- spread     두 값 사이 간격(diff) : 재료 → 공정 → 제품 소품을 화살표로 → 두 가격 높이 + 점선 연장 → 괄호로 차이(이름·식)
                               → 한쪽 값이 바뀌면 옛 높이는 점선 윤곽으로 남고 간격이 줄어듦
- share      전체 중 몫      : 전체 막대(100%) → 부분이 차례로 채워짐 → 비교 눈금(예: 3분의 1) → 관련 구간을 괄호로 묶어 합계

박자 형식 (모든 장면 공통):
  "beats": [{"say": "...", "show": ["event", "after"], "at": {"after": "제재 뒤에도"}}, ...]
  show 에 적은 부품이 그 박자에 나온다. at 에 대사 속 단어를 적으면 그 단어를 말하는 순간에 맞춘다
  (없으면 박자 시작부터 0.5초 간격). show 가 없는 박자는 앞 화면을 그대로 둔다.
"""
from __future__ import annotations

import html as H

from . import paper
from .paper import fit

W, HH = 1920, 1080
CARD = "#FDFCF8"
MUTED = "#55595f"
INK = "#1F242E"
RED = "#B8322E"
NAVY = "#23418C"
HEAVY = paper.FONT_DIR / "BlackHanSans-Regular.ttf"   # 굵은 제목·숫자 (OFL)
BOLD = paper.SANS_X                                     # 라벨 (나눔고딕 ExtraBold)
FAM = {str(HEAVY): "heavy", str(BOLD): "sans-x", str(paper.PEN): "pen", str(paper.SANS): "sans"}
CARD_INK = "#1E2330"   # 카드 안 그림·글자 (밝은 카드 위라 테마가 바뀌어도 그대로)

# 테마: 바탕만 바꾸고 연출은 그대로 (2026-11-20 사용자: "화면이 꼭 종이가 아니어도")
#   paper  실사 구겨진 종이 (기본)   light  그래픽 팩(스킨)의 바탕 그대로, 색은 종이와 같음   dark  숯색 무대, 글자·선은 밝게
THEMES = {
    "dark": {"#1F242E": "#ECE8E0", "#20242C": "#D9D5CC", "#55595f": "#A8ACB3", "#3A3F48": "#C9CCD2", "#4A4E55": "#B4B8BF",
             "#B8322E": "#E5533F", "#B5302B": "#F0614C", "#C33A31": "#E2483A", "#C2463C": "#E0503F", "#8E2420": "#9E2A22",
             "#7E1C18": "#8C241C", "rgba(30,24,16,": "rgba(0,0,0,", "rgba(238,233,223,.94)": "rgba(34,36,42,.94)",
             "#2E7D4F": "#62C98A"},
}


def _apply_theme(D, theme: str):
    m = THEMES.get(theme)
    if not m:
        return
    def sub(x: str) -> str:
        for a, b in m.items():
            x = x.replace(a, b)
        return x
    D.items[:] = [sub(x) for x in D.items]
    D.svg[:] = [sub(x) for x in D.svg]
    if theme == "dark":   # 장 꼬리표(왼쪽 위)는 스킨 잉크색 그대로라 숯색 무대 위에서 안 보였음 (대비 1.1:1) → 밝게
        ink = f"color:{getattr(D, 'ink', '')};"
        for lst in (D.items, getattr(D, "hud", [])):
            lst[:] = [x.replace(ink, "color:#ECE8E0;", 1) if "left:56px;top:38px" in x else x for x in lst]
    for q in D.rq:
        for k in ("stroke", "fill"):
            if isinstance(q["opts"].get(k), str):
                q["opts"][k] = sub(q["opts"][k])

SHADOW = "0 1px 1px rgba(30,24,16,.18),0 4px 6px rgba(30,24,16,.14),0 14px 24px rgba(30,24,16,.18)"

# 붓 자국: 가장자리를 흔들고(변위) 마른 붓 결(가로 줄무늬 투명도)을 입힌다
DEFS = """<defs>
<filter id="xbrush" filterUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080">
 <feTurbulence type="fractalNoise" baseFrequency="0.03 0.08" numOctaves="3" seed="3" result="n"/>
 <feDisplacementMap in="SourceGraphic" in2="n" scale="9" xChannelSelector="R" yChannelSelector="G" result="d"/>
 <feTurbulence type="fractalNoise" baseFrequency="0.012 0.55" numOctaves="2" seed="11" result="s"/>
 <feColorMatrix in="s" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.3 1.55" result="sa"/>
 <feComposite in="d" in2="sa" operator="in"/>
</filter>
<filter id="xink" filterUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080">
 <feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="2" seed="5" result="n"/>
 <feDisplacementMap in="SourceGraphic" in2="n" scale="3" xChannelSelector="R" yChannelSelector="G"/>
</filter>
</defs>"""


def _setup(D, sc: dict, title: bool = True):
    """설명 무대 공통 바탕: 실사 구겨진 종이, 굵은 글꼴, 붓 필터, 왼쪽 위 제목 (2026-11-20 사용자: 배경부터 디테일 부족)."""
    import shutil
    from .. import config
    from . import crumple
    work = getattr(D, "_work", None)
    if work is not None:
        a = work / "assets"
        (a / "fonts").mkdir(parents=True, exist_ok=True)
        if not (a / "fonts" / HEAVY.name).exists():
            shutil.copy(HEAVY, a / "fonts" / HEAVY.name)
        theme = sc.get("theme", "paper")
        bg = (crumple.dark(config.CACHE_DIR) if theme == "dark" else
              crumple.background(config.CACHE_DIR, seed=int(sc.get("paper_seed", 7))) if theme == "paper" else None)
        if bg is not None:   # light: 그래픽 팩 바탕 그대로
            if not (a / bg.name).exists():
                shutil.copy(bg, a / bg.name)
            D.media.insert(0, f'<img src="assets/{bg.name}" style="position:absolute;left:0;top:0;width:{W}px;height:{HH}px">')
            if theme == "dark":   # 그림이 늦게 그려지는 첫 몇 프레임에 밝은 페이지가 비치던 것(번쩍임) — 같은 색 바탕을 먼저 깔아 둠 (2026-11-30)
                D.media.insert(0, f'<div style="position:absolute;left:0;top:0;width:{W}px;height:{HH}px;background:#262931"></div>')
    if not getattr(D, "typeset", None):   # 글꼴 체계가 있으면 그쪽 'heavy' 를 덮어쓰지 않음 (2026-11-21: 차분한 모드에서 설명 무대만 블랙한산스로 남음)
        D.css.append(f"@font-face{{font-family:heavy;src:url('assets/fonts/{HEAVY.name}')}}")
    D.svg.insert(0, DEFS)
    D.label(sc.get("label", ""))
    D.chapter_tag(sc.get("_chnum", ""), sc.get("_chtitle", ""), dark=sc.get("theme") == "dark")   # 어두운 판에서 장 이름이 바탕에 묻히지 않게 (2026-11-25)
    if title and sc.get("title"):   # 레퍼런스처럼 왼쪽 위에 작고 굵게 (가운데 큰 제목·밑줄 대신)
        _txt(D, 150, 112, sc["title"], HEAVY, 44, "#3A3F48", at=0.15, anchor="lm")


PAD = "rgba(238,233,223,.94)"   # 글자 받침(무대 바탕색) — 어두운 무대에서는 THEMES 가 어두운 색으로 바꿈


def _txt(D, x, y, s, font, size, color, at=None, gap=0.12, dur=0.45, anchor="mm", ls=0.0, shadow=False, pad=False):
    """글자 하나 (굵은 글꼴 포함). hyper.Doc.text 와 같은 등장 방식, id 도 같은 규칙.
    pad: 글자 뒤에 무대 바탕색 받침을 깔고 선보다 위에 그림 — 화살표 이름표가 다른 선에 겹쳐 읽히지 않던 문제 (2026-11-20 사용자: "옮겨감 이런 글씨가 선에 겹쳣어요")."""
    i = D._id()
    fam = FAM.get(str(font), "sans")
    ax = {"m": "-50%", "l": "0", "r": "-100%"}[anchor[0]]
    sh = ";text-shadow:0 2px 3px rgba(30,24,16,.18)" if shadow else ""
    pd = f";z-index:6;background:{PAD};padding:2px 12px;border-radius:10px" if pad else ""
    D.items.append(f'<div id="{i}w" class="t" style="left:{x:.0f}px;top:{y:.0f}px;font-family:{fam};font-size:{size:.0f}px;'
                   f'color:{color};letter-spacing:{ls}px;transform:translate({ax},-50%){sh}{pd}"><span id="{i}">{H.escape(s)}</span></div>')
    if pad:   # 받침도 글자와 함께 나타남
        D.js.append(f'tl.set("#{i}w",{{opacity:0}},0);tl.to("#{i}w",{{opacity:1,duration:0.2}},{D.at(at, 0):.2f});')
    t = D.at(at, gap)
    D.js.append(f'tl.fromTo("#{i}",{{opacity:0,y:18}},{{opacity:1,y:0,duration:{dur},ease:"power2.out"}},{t:.2f});')
    return t


def _path_draw(D, d: str, color: str, width: float, at: float, dur: float = 0.5, flt: str = "", opacity: float = 1.0):
    """SVG 경로를 그려지듯 (붓 필터 선택)."""
    i = D._id()
    f = f' filter="url(#{flt})"' if flt else ""
    D.svg.append(f'<path id="{i}" d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" '
                 f'stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" opacity="{opacity}"{f}/>')
    D.js.append(f'tl.to("#{i}",{{strokeDashoffset:0,duration:{dur},ease:"power2.inOut"}},{at:.2f});')
    return i


def _chip(size: int, uid: str) -> str:
    """금색 다리가 달린 칩 그림 (선 아이콘 대신 물체처럼)."""
    pins = []
    for k in range(7):
        o = 22 + k * 9.3
        pins += [f'<rect x="{o:.1f}" y="6" width="4.6" height="14" rx="1"/>', f'<rect x="{o:.1f}" y="80" width="4.6" height="14" rx="1"/>',
                 f'<rect x="6" y="{o:.1f}" width="14" height="4.6" rx="1"/>', f'<rect x="80" y="{o:.1f}" width="14" height="4.6" rx="1"/>']
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 100 100"><defs>'
            f'<linearGradient id="g{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F3D27A"/>'
            f'<stop offset=".5" stop-color="#C9962E"/><stop offset="1" stop-color="#8A6418"/></linearGradient>'
            f'<linearGradient id="b{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2E4A8E"/>'
            f'<stop offset="1" stop-color="#121E44"/></linearGradient>'
            f'<radialGradient id="d{uid}" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#3F64B8"/>'
            f'<stop offset="1" stop-color="#16244F"/></radialGradient></defs>'
            f'<g fill="url(#g{uid})" stroke="#7A5512" stroke-width=".6">{"".join(pins)}</g>'
            f'<rect x="17" y="17" width="66" height="66" rx="5" fill="url(#b{uid})" stroke="url(#g{uid})" stroke-width="3"/>'
            f'<rect x="28" y="28" width="44" height="44" rx="2.5" fill="url(#d{uid})" stroke="#0B1330" stroke-width="1.2"/>'
            f'<path d="M30 31 L56 31 L30 57 Z" fill="#fff" opacity=".13"/>'
            f'<circle cx="24" cy="24" r="2.2" fill="#C9962E"/></svg>')


# ---------------------------------------------------------------- 공통
def _schedule(sc: dict, bt: list) -> dict:
    """부품 이름 → 등장 시각(장면 안 초). 같은 부품을 두 번 적으면 처음 것."""
    from . import motion2
    when: dict = {}
    for k, (b, (t0, d)) in enumerate(zip(sc["beats"], bt)):
        words = b.get("at") or {}
        for i, part in enumerate(b.get("show") or []):
            if part in when:
                continue
            t = t0 + 0.2 + i * 0.5
            if words.get(part) and sc.get("_project_dir"):
                t = max(t0, motion2.row_time(sc, k, b, t0, d, words[part]) - 0.1)
            when[part] = (round(t, 2), d, t0)
    return when


def _div(D, style: str, inner: str = "") -> str:
    i = D._id()
    D.items.append(f'<div id="{i}" style="position:absolute;{style}">{inner}</div>')
    return i


def _pop(D, i: str, at: float, frm: str = "opacity:0,scale:0.6", to: str = "opacity:1,scale:1", dur: float = 0.4,
         ease: str = "back.out(2)"):
    D.js.append(f'tl.fromTo("#{i}",{{{frm}}},{{{to},duration:{dur},ease:"{ease}"}},{at:.2f});')


def _dashed(D, x0, y0, x1, y1, color, at, width=3, dur=0.5):
    """점선 기준선 (그려지듯 왼쪽→오른쪽으로 나타남)."""
    i = D._id()
    D.svg.append(f'<line id="{i}" x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="{color}" '
                 f'stroke-width="{width}" stroke-dasharray="14 10" stroke-linecap="round" style="opacity:0"/>')
    j = D._id()
    D.svg.append(f'<clipPath id="{j}"><rect x="{min(x0, x1) - 10:.0f}" y="{min(y0, y1) - 10:.0f}" width="0" '
                 f'height="{abs(y1 - y0) + 20:.0f}"/></clipPath>')
    D.svg[-2] = D.svg[-2].replace('style="opacity:0"', f'style="opacity:0" clip-path="url(#{j})"')
    D.js.append(f'tl.set("#{i}",{{opacity:1}},{at:.2f});'
                f'tl.to("#{j} rect",{{attr:{{width:{abs(x1 - x0) + 20:.0f}}},duration:{dur},ease:"power1.inOut"}},{at:.2f});')
    return i


def _bracket_v(D, x, ya, yb, color, at, side="right"):
    """세로 괄호 (두 높이 사이). side=right 면 '}' 모양."""
    s = 1 if side == "right" else -1
    m = (ya + yb) / 2
    pts = [[x, ya], [x + 18 * s, ya + 14], [x + 18 * s, m - 12], [x + 34 * s, m], [x + 18 * s, m + 12], [x + 18 * s, yb - 14], [x, yb]]
    return D.rough("curve", [pts], color, 4, at=at, dur=0.45, roughness=0.6)


def _bracket_h(D, xa, xb, y, color, at):
    """가로 괄호 (구간 위, 가운데가 위로 뾰족)."""
    m = (xa + xb) / 2
    pts = [[xa, y], [xa + 14, y - 18], [m - 12, y - 18], [m, y - 34], [m + 12, y - 18], [xb - 14, y - 18], [xb, y]]
    return D.rough("curve", [pts], color, 4, at=at, dur=0.45, roughness=0.6)


def _head(D, sc):
    _setup(D, sc)


# ---------------------------------------------------------------- afterline: 사건 이후 누적
def s_afterline(D, sc: dict, bt: list, dur: float):
    """시간선 위 사건 표식 → 이후 구간 → 카드 누적 → 수량 문구 (벤치마크 4:52~4:57)."""
    _head(D, sc)
    when = _schedule(sc, bt)
    first = bt[0][0]
    ev = sc.get("event", {})
    y, x0, x1, ex = 560, 170, 1760, 330
    t_ev = when.get("event", (first + 0.2,))[0]
    _path_draw(D, f"M{x0} {y} L{ex + 40} {y + 1}", "#20242C", 5, t_ev - 0.15, 0.35, "xink")
    # 사건 표식: 붓으로 칠한 금지 표시(기본) 또는 아이콘
    if ev.get("mark", "ban") == "ban":
        r = 62
        circ = f"M{ex} {y - r} A{r} {r} 0 1 1 {ex - 0.1} {y - r}"
        _path_draw(D, circ, "#7E1C18", 24, t_ev + 0.02, 0.5, "xbrush", 0.55)   # 아래 짙은 붓
        _path_draw(D, circ, "#C33A31", 17, t_ev, 0.5, "xbrush")
        k = r * 0.7
        _path_draw(D, f"M{ex - k} {y - k} L{ex + k} {y + k}", "#C33A31", 17, t_ev + 0.45, 0.22, "xbrush")
    else:
        D.icon(ev["mark"], ex, y, 130, RED, at=t_ev)
    D.sfx.append(("pop", t_ev))
    if ev.get("name"):
        _txt(D, ex, y - 140, ev["name"], HEAVY, fit(HEAVY, ev["name"], 56, 360).size, INK, at=t_ev + 0.3, ls=-0.5)
    if ev.get("date"):
        _txt(D, ex + 40, y + 130, ev["date"], HEAVY, fit(HEAVY, ev["date"], 36, 440).size, "#4A4E55", at=t_ev + 0.45)
    # 이후 구간: 붉은 붓 띠가 오른쪽으로 칠해짐
    t_af = when.get("after", (t_ev + 1.0,))[0]
    _path_draw(D, f"M{ex + 75} {y + 1} L{x1} {y - 2}", "#8E2420", 28, t_af + 0.03, 0.9, "xbrush", 0.6)
    _path_draw(D, f"M{ex + 75} {y} L{x1} {y - 2}", "#C2463C", 22, t_af, 0.9, "xbrush", 1.0)
    if ev.get("tag"):
        _txt(D, ex + 200, y + 46, ev["tag"], paper.PEN, 50, RED, at=t_af + 0.3)
    D.sfx.append(("whoosh-short", t_af))
    # 카드 누적: 같은 간격으로 하나씩, 선 위에 살짝 기울어 놓임
    it = sc.get("items", {})
    labels = it.get("labels") or [str(k + 1) for k in range(int(it.get("count", 6)))]
    n = len(labels)
    t_it, d_it, _ = when.get("items", (t_af + 0.8, 3.0, 0))
    span = min(max(d_it * 0.75, 0.9), 0.45 * n + 0.4)
    lx0, lx1 = 590, 1650
    step = (lx1 - lx0) / max(n - 1, 1) if n > 1 else 0
    cw = min(168, step * 0.8 if n > 1 else 168)
    chh = cw * 1.2
    import numpy as _np
    rr = _np.random.default_rng(sc.get("id", 1) * 13)
    for k, lab in enumerate(labels):
        cx = lx0 + k * step if n > 1 else (lx0 + lx1) / 2
        at = t_it + span * k / max(n - 1, 1)
        ic = it.get("icon", "chip")
        if ic == "chip":
            mk = _chip(int(cw * 0.66), f"{sc.get('id', 0)}_{k}")
        else:
            from .icons import svg_markup
            mk = svg_markup(ic, int(cw * 0.55), CARD_INK) or ""
        lsz = fit(HEAVY, lab, 56, cw - 20).size
        rot = rr.uniform(-1.6, 1.6)
        card = (f'<div style="width:{cw:.0f}px;height:{chh:.0f}px;background:linear-gradient(180deg,#FFFEFB,#F1EEE6);'
                f'border-radius:7px;box-shadow:{SHADOW};display:flex;flex-direction:column;align-items:center;'
                f'justify-content:center;gap:2px;transform:rotate({rot:.2f}deg)">{mk}<div style="font-family:heavy;'
                f'font-size:{lsz}px;color:{NAVY};line-height:1">{H.escape(lab)}</div></div>')
        cid = _div(D, f"left:{cx - cw / 2:.0f}px;top:{y - 22 - chh:.0f}px", card)
        _pop(D, cid, at, "opacity:0,y:-36,scale:0.86", "opacity:1,y:0,scale:1", 0.38, "back.out(1.8)")
        D.sfx.append(("click-soft", at))
    # 수량 문구: 앞은 먹색, 강조는 붉게 크게
    hl = sc.get("headline")
    if hl:
        t_hl = when.get("headline", (t_it + span + 0.4,))[0]
        pre, emph = hl.get("pre", ""), hl.get("emph", "")
        fp, fe = paper.F(HEAVY, 50), paper.F(HEAVY, 92)
        wp, we = fp.getlength(pre + " "), fe.getlength(emph)
        cx = (lx0 + lx1) / 2 + 40
        xs = cx - (wp + we) / 2
        _txt(D, xs, y + 122, pre, HEAVY, 50, INK, at=t_hl, anchor="lm")
        _txt(D, xs + wp, y + 114, emph, HEAVY, 92, "#B5302B", at=t_hl + 0.2, anchor="lm", shadow=True)
        D.sfx.append(("pop", t_hl + 0.2))


# ---------------------------------------------------------------- spread: 두 값 사이 간격
def s_spread(D, sc: dict, bt: list, dur: float):
    """재료 → 공정 → 제품 소품, 두 가격 높이, 점선 연장, 괄호 차이, 값이 바뀌면 옛 높이는 점선 윤곽 (벤치마크 9:09~10:15)."""
    _head(D, sc)
    when = _schedule(sc, bt)
    first = bt[0][0]
    steps = sc.get("steps", [])
    xs = [330, 860, 1390][: len(steps)] if len(steps) <= 3 else [330 + k * 1060 / (len(steps) - 1) for k in range(len(steps))]
    yi = 290
    t_st = when.get("steps", (first + 0.2, 3.0, first))
    for k, (st, x) in enumerate(zip(steps, xs)):
        at = t_st[0] + k * 0.7
        if st.get("word") and sc.get("_project_dir"):   # 소품마다 그 이름을 말하는 순간
            from . import motion2
            for kb, (b, (tb, db)) in enumerate(zip(sc["beats"], bt)):
                if st["word"] in b.get("say", ""):
                    at = max(tb, motion2.row_time(sc, kb, b, tb, db, st["word"]) - 0.1)
                    break
        from .icons import svg_markup
        mk = svg_markup(st.get("icon", "package"), 112, CARD_INK) or ""
        rot = (-1.4, 1.1, -0.8, 1.5)[k % 4]
        sid = _div(D, f"left:{x - 92}px;top:{yi - 92}px;width:184px;height:184px;border-radius:14px;"
                      f"background:linear-gradient(180deg,#FFFEFB,#EFEBE2);box-shadow:{SHADOW};display:flex;align-items:center;"
                      f"justify-content:center;transform:rotate({rot}deg)", mk)
        _pop(D, sid, at, "opacity:0,y:-30,scale:0.85", "opacity:1,y:0,scale:1", 0.4, "back.out(1.8)")
        _txt(D, x, yi + 130, st.get("label", ""), HEAVY, fit(HEAVY, st.get("label", ""), 40, 300).size, INK, at=at + 0.1)
        if k:
            _path_draw(D, f"M{xs[k - 1] + 120} {yi} L{x - 125} {yi}", "#3A3F48", 6, at - 0.4, 0.35, "xink")
            _path_draw(D, f"M{x - 145} {yi - 16} L{x - 122} {yi} L{x - 145} {yi + 16}", "#3A3F48", 6, at - 0.1, 0.15, "xink")
        D.sfx.append(("pop", at))
    # 가격 블록: 첫 소품 아래 '재료값', 마지막 소품 아래 '제품값'
    lo, hi = sc["low"], sc["high"]
    base, top = 970, 545
    vmax = max(hi["value"], lo["value"], (sc.get("change") or {}).get("value", 0)) * 1.08
    hgt = lambda v: (base - top) * v / vmax   # noqa: E731
    bw = 210
    xl, xh = xs[0], xs[-1]
    D.rough("line", [xl - 200, base, xh + 230, base + 1], INK, 3, at=when.get("low", (first + 1,))[0] - 0.2, dur=0.4)

    def block(x, v, col, at, label, txt):
        h = hgt(v)
        bid = _div(D, f"left:{x - bw / 2:.0f}px;top:{base - h:.0f}px;width:{bw}px;height:{h:.0f}px;"
                      f"background:linear-gradient(90deg,{col}F2,{col}CC 55%,{col}E6);box-shadow:{SHADOW};"
                      f"border-radius:6px 6px 0 0;transform-origin:center bottom")
        _pop(D, bid, at, "scaleY:0", "scaleY:1", 0.6, "power2.out")
        vid = f"e{D.n + 1}"   # 값 글자 id (D.text 가 다음에 만드는 것)
        _txt(D, x, base - h - 40, txt, HEAVY, 52, col, at=at + 0.4)
        _txt(D, x, base + 40, label, BOLD, fit(BOLD, label, 34, 280).size, col, at=at + 0.2)
        return bid, vid

    t_lo = when.get("low", (first + 1.0,))[0]
    block(xl, lo["value"], INK, t_lo, lo["label"], lo.get("text", str(lo["value"])))
    yl = base - hgt(lo["value"])
    _dashed(D, xl + bw / 2, yl, xh + 170, yl, INK, t_lo + 0.6, dur=0.8)   # 재료값 높이를 제품 쪽까지 연장
    t_hi = when.get("high", (t_lo + 1.0,))[0]
    hid, hv = block(xh, hi["value"], RED, t_hi, hi["label"], hi.get("text", str(hi["value"])))
    D.sfx.append(("pencil", t_lo + 0.6))
    # 괄호: 두 높이 사이 = 차이
    g = sc.get("diff", {})
    yh = base - hgt(hi["value"])
    bx = xh + bw / 2 + 30
    t_g = when.get("diff", (t_hi + 1.0,))[0]
    ch = sc.get("change")
    t_c = when.get("change", (None,))[0] if ch else None
    kb = len(D.rq)   # 앞 괄호 (값이 바뀌면 흐리게)
    _bracket_v(D, bx, yh, yl, RED, t_g)
    gl = g.get("label", "")
    gsz = fit(HEAVY, gl, 54, W - bx - 70).size
    _txt(D, bx + 50, (yh + yl) / 2 - (24 if g.get("formula") else 0), gl, HEAVY, gsz, RED, at=t_g + 0.3, anchor="lm")
    if g.get("formula"):
        _txt(D, bx + 50, (yh + yl) / 2 + 32, g["formula"], paper.PEN, fit(paper.PEN, g["formula"], 34, W - bx - 80).size, MUTED,
               at=t_g + 0.6, anchor="lm")
    D.sfx.append(("pencil", t_g))
    if ch and t_c is not None:
        # 옛 높이는 점선 윤곽으로 남기고, 제품 블록이 새 높이로 내려간다. 옛 값·옛 괄호는 흐리게.
        h_old, h_new = hgt(hi["value"]), hgt(ch["value"])
        ghost = _div(D, f"left:{xh - bw / 2:.0f}px;top:{base - h_old:.0f}px;width:{bw}px;height:{h_old:.0f}px;"
                        f"border:3px dashed {RED};border-bottom:none;border-radius:6px 6px 0 0;opacity:0")
        D.js.append(f'tl.to("#{ghost}",{{opacity:.6,duration:.2}},{t_c:.2f});')
        D.js.append(f'tl.to("#{hid}",{{scaleY:{h_new / h_old:.4f},duration:.9,ease:"power2.inOut"}},{t_c + 0.1:.2f});')
        D.js.append(f'tl.to(".r{kb},#{hv}",{{opacity:.22,duration:.3}},{t_c:.2f});')
        D.arrow(xh - bw / 2 - 40, base - h_old + 10, xh - bw / 2 - 40, base - h_new - 10, RED, at=t_c + 0.2)
        _txt(D, xh, base - h_new - 40, ch.get("text", str(ch["value"])), HEAVY, 52, RED, at=t_c + 1.0)
        if base - h_new < yl - 30:
            _bracket_v(D, bx, base - h_new, yl, RED, t_c + 1.1)
        if ch.get("label"):
            lx = xh - bw / 2 - 90   # 블록 왼쪽 빈 곳 (두 블록 사이)
            _txt(D, lx, yl - 70, ch["label"], paper.PEN, fit(paper.PEN, ch["label"], 50, lx - xl - bw / 2 - 40).size, INK,
                   at=t_c + 1.3, anchor="rm")
        D.sfx.append(("whoosh-short", t_c))


# ---------------------------------------------------------------- share: 전체 중 몫
def s_share(D, sc: dict, bt: list, dur: float):
    """전체 막대 → 부분이 차례로 채워짐 → 비교 눈금 → 괄호로 합계 (벤치마크 4:35~4:43)."""
    _head(D, sc)
    when = _schedule(sc, bt)
    first = bt[0][0]
    x0, x1, y, h = 260, 1660, 580, 140
    t_tot = when.get("total", (first + 0.2,))[0]
    bar = _div(D, f"left:{x0}px;top:{y}px;width:{x1 - x0}px;height:{h}px;border-radius:8px;"
                  f"background:linear-gradient(180deg,#FFFEFB,#EEEAE1);box-shadow:{SHADOW};transform-origin:left center")
    _pop(D, bar, t_tot, "opacity:0,scaleX:0.2", "opacity:1,scaleX:1", 0.6, "power2.out")
    if sc.get("total"):
        _txt(D, x1, y + h + 55, sc["total"], BOLD, 34, MUTED, at=t_tot + 0.4, anchor="rm")
    _txt(D, x0, y + h + 55, "0", BOLD, 30, MUTED, at=t_tot + 0.4)
    _txt(D, x1, y - 30, "100%", BOLD, 30, MUTED, at=t_tot + 0.4)
    total = float(sc.get("of", 100))
    cols = ["#B8322E", "#E08A3C", NAVY, "#2E7D4F"]
    xa = x0
    seg = []
    for k, p in enumerate(sc.get("parts", [])):
        w = (x1 - x0) * p["value"] / total
        col = p.get("color") or cols[k % len(cols)]
        t = when.get(f"p{k}", (t_tot + 0.8 + k * 1.2,))[0]
        i = _div(D, f"left:{xa + 6:.0f}px;top:{y + 8}px;width:{w - 6:.0f}px;height:{h - 16}px;border-radius:4px;"
                    f"background:linear-gradient(180deg,{col},{col}D9);box-shadow:inset 0 -6px 10px rgba(0,0,0,.12);"
                    f"transform-origin:left center")
        _pop(D, i, t, "scaleX:0", "scaleX:1", 0.7, "power2.out")
        lab = p["label"] + (f' {p["text"]}' if p.get("text") else "")
        _txt(D, xa + w / 2, y + h + 55 + (48 if k % 2 else 0), lab, BOLD, fit(BOLD, lab, 36, max(w + 120, 260)).size,
               col, at=t + 0.4)
        D.sfx.append(("pop", t))
        seg.append((xa, xa + w))
        xa += w
    mk = sc.get("mark")
    if mk:
        t = when.get("mark", (xa,))[0] if "mark" in when else (first + 2)
        xm = x0 + (x1 - x0) * mk["value"] / total
        _dashed(D, xm, y - 70, xm, y + h + 20, INK, t, width=4, dur=0.4)
        _txt(D, xm, y - 100, mk.get("label", ""), paper.PEN, 58, INK, at=t + 0.2)
    sm = sc.get("sum")
    if sm and seg:
        t = when.get("sum", (first + 3,))[0]
        idx = sm.get("parts", list(range(len(seg))))
        xa_, xb_ = seg[idx[0]][0], seg[idx[-1]][1]
        _bracket_h(D, xa_ + 4, xb_ - 4, y - 14, RED, t)
        ty = y - 175 if mk else y - 85   # 눈금 글자(y-100)보다 위
        _txt(D, (xa_ + xb_) / 2, ty, sm.get("label", ""), HEAVY, fit(HEAVY, sm.get("label", ""), 58, 900).size, RED,
               at=t + 0.3)
        D.sfx.append(("pencil", t))


# ---------------------------------------------------------------- 등록
# ---------------------------------------------------------------- motionboard: 자유 무대 (인물·물체·글자·선을 놓고 박자마다 움직임)
TONES = {"navy": ("#4C6AA8", "#22345F"), "red": ("#D4644F", "#8E2E22"), "gray": ("#8C929C", "#4A505A"),
         "green": ("#5E9A6E", "#2C5A3A"), "gold": ("#D7A94B", "#8A6418")}


def _person_svg(size: int, uid: str, tone: str = "navy") -> str:
    """얼굴 없는 인물 실루엣 (상반신, 면 음영). 특정인을 그리지 않는다 — 실제 인물은 photo 로."""
    a, b = TONES.get(tone, TONES["navy"])
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 100 100"><defs>'
            f'<linearGradient id="pb{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
            f'<radialGradient id="ph{uid}" cx=".38" cy=".32" r=".75"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></radialGradient></defs>'
            f'<path d="M14 100 C14 74 30 63 50 63 C70 63 86 74 86 100 Z" fill="url(#pb{uid})"/>'
            f'<path d="M42 63 L50 76 L58 63 Z" fill="#F4F1EA" opacity=".9"/>'
            f'<rect x="44" y="52" width="12" height="13" rx="4" fill="{b}"/>'
            f'<ellipse cx="50" cy="37" rx="17" ry="19" fill="url(#ph{uid})"/>'
            f'<path d="M37 30 C40 18 60 16 64 30" fill="none" stroke="#fff" stroke-opacity=".18" stroke-width="3" stroke-linecap="round"/></svg>')


def _asset(D, sc, src: str) -> str | None:
    """프로젝트 안 그림(인물 사진·소품 컷아웃)을 장면 assets 로 복사하고 상대 경로를 돌려준다."""
    import shutil
    from pathlib import Path
    p = Path(src)
    if not p.is_absolute() and sc.get("_project_dir"):
        p = Path(sc["_project_dir"]) / src
    if not p.exists() or getattr(D, "_work", None) is None:
        return None
    dst = D._work / "assets" / f"b_{p.name}"
    if not dst.exists():
        shutil.copy(p, dst)
    return f"assets/{dst.name}"


def _el_html(D, sc, key: str, el: dict) -> tuple[str, float, float]:
    """요소 하나의 HTML 과 크기(w,h). 위치는 바깥 div 가 잡는다."""
    k = el.get("kind", "card")
    uid = f"{sc.get('id', 0)}_{key}"
    rot = el.get("rot", 0)
    if k == "person":
        w = el.get("w", 230)
        ph = _asset(D, sc, el["photo"]) if el.get("photo") else None
        pic_h = w * 1.05
        pic = (f'<img src="{ph}" style="width:{w - 24:.0f}px;height:{pic_h:.0f}px;object-fit:cover;border-radius:4px;'
               f'filter:{el.get("filter", "grayscale(.15) contrast(1.05)")}">' if ph else
               f'<div style="width:{w - 24:.0f}px;height:{pic_h:.0f}px;border-radius:4px;background:linear-gradient(180deg,#E9E5DC,#D9D4C8);'
               f'display:flex;align-items:flex-end;justify-content:center;overflow:hidden">{_person_svg(int(w - 30), uid, el.get("tone", "navy"))}</div>')
        name = H.escape(el.get("name", ""))
        role = H.escape(el.get("role", ""))
        nsz = fit(HEAVY, el.get("name", ""), 40, w - 30).size
        rsz = fit(BOLD, el.get("role", ""), 24, w - 30).size
        h = pic_h + 24 + (nsz + 8 if name else 0) + (rsz + 8 if role else 0) + 8
        inner = (f'<div style="width:{w}px;padding:12px 12px 10px;background:linear-gradient(180deg,#FFFEFB,#F1EEE6);border-radius:6px;'
                 f'box-shadow:{SHADOW};transform:rotate({rot}deg);display:flex;flex-direction:column;align-items:center;gap:4px">{pic}'
                 + (f'<div style="font-family:heavy;font-size:{nsz}px;color:{CARD_INK};line-height:1.1;margin-top:6px">{name}</div>' if name else "")
                 + (f'<div style="font-family:sans-x;font-size:{rsz}px;color:#5B606A;line-height:1.1">{role}</div>' if role else "")
                 + "</div>")
        return inner, w, h
    if k == "card":
        w = el.get("w", 180)
        lab = el.get("label", "")
        lsz = fit(HEAVY, lab, el.get("size", 46), w - 20).size if lab else 0
        # 아이콘은 카드 폭에 비례하지 않고 상한을 둠 — 넓은 카드가 덩달아 커지지 않게 (2026-11-23 사용자: "살짝 커요")
        ic = min(w * 0.58, el.get("icon_px", 112))
        h = el.get("h", ic + (lsz * 1.1 + 52 if lab else 44))
        if el.get("img"):
            ph = _asset(D, sc, el["img"])
            mk = f'<img src="{ph}" style="width:{ic * 1.3:.0f}px;height:{ic * 1.3:.0f}px;object-fit:contain">' if ph else ""
            h += ic * 0.3
        elif el.get("icon") == "chip":
            mk = _chip(int(ic * 1.1), uid)
            h += ic * 0.1
        else:
            from .icons import svg_markup
            mk = svg_markup(el.get("icon", "package"), int(ic), CARD_INK) or ""
        col = {"red": "#B5302A", "navy": NAVY}.get(el.get("color", "navy"), el.get("color", NAVY))   # 카드 안 빨강은 밝은 카드 위 — 어두운 테마 변환(#B5302B→밝은 빨강)에서 빼려고 한 자리 다른 값 (대비 2.9:1, 2026-11-21)
        # 카드 아래 큰 숫자 (2026-11-20 사용자: "숫자가 안보입니다" · "2~4% 뭉뚱그리지 말고 제대로 각각") — 음수 빨강·양수 초록
        val = str(el.get("value", ""))
        vcol = {"-": "#B5302A", "−": "#B5302A", "+": "#1E7A46"}.get(val[:1], CARD_INK)
        vsz = fit(HEAVY, val, el.get("vsize", 50), w - 16).size if val else 0
        if val:
            h += vsz * 1.1 + 6
        h = max(h, el.get("_minh", 0))
        inner = (f'<div style="width:{w:.0f}px;height:{h:.0f}px;background:linear-gradient(180deg,#FFFEFB,#F1EEE6);border-radius:8px;'
                 f'box-shadow:{SHADOW};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;'
                 f'transform:rotate({rot}deg)">{mk}'
                 + (f'<div class="lb" style="font-family:heavy;font-size:{lsz}px;color:{col};line-height:1;white-space:nowrap">{H.escape(lab)}</div>' if lab else "")
                 + (f'<div style="font-family:heavy;font-size:{vsz}px;color:{vcol};line-height:1.05;white-space:nowrap">{H.escape(val)}</div>' if val else "")
                 + "</div>")
        return inner, w, h
    if k == "img":   # 투명 PNG 소품 그대로 (그림자만)
        w = el.get("w", 260)
        ph = _asset(D, sc, el["img"])
        inner = (f'<img src="{ph}" style="width:{w}px;filter:drop-shadow(0 6px 8px rgba(30,24,16,.25));transform:rotate({rot}deg)">'
                 if ph else "")
        return inner, w, el.get("h", w)
    if k == "text":
        size = el.get("size", 56)
        col = {"red": "#B5302B", "ink": INK, "muted": MUTED, "navy": NAVY, "green": "#2E7D4F"}.get(el.get("color", "ink"), el.get("color", INK))
        font = paper.PEN if el.get("pen") else HEAVY
        if el.get("pen") and getattr(D, "typeset", None):   # 글꼴 체계가 펜을 고딕으로 바꾸면 폭도 고딕으로 잼
            font = D.typeset["alias"].get("pen", paper.PEN)
        fam = "pen" if el.get("pen") else "heavy"
        w = paper.F(font, size).getlength(el.get("text", "")) + 10
        inner = (f'<div style="font-family:{fam};font-size:{size}px;color:{col};white-space:nowrap;line-height:1.1;'
                 f'transform:rotate({rot}deg)">{H.escape(el.get("text", ""))}</div>')
        return inner, w, size * 1.15
    if k == "tiles":
        return _tiles_html(el)
    return "", 0, 0


# 2026-12-07 사용자: "이런 부분 그래픽으로 시각화하면 더 잘 이해할 수 있지 않나요? 굳이 카드로 할 이유가 없어 보이네요"
# (칩 병목 편 '가로세로 2배 칩 넓이 ×4 · 문 ×2' 카드) — 넓이·둘레·개수처럼 '얼마만큼'을 칸으로 보여 주는 무대 사물.
TILE_FILL, TILE_BODY, TILE_LINE, TILE_DOOR, TILE_HOT = "#D9AE57", "#353B47", "#9DA2AA", "#7FB7E8", "#E5533F"


def _tiles_geom(el: dict) -> dict:
    """칸 사물의 크기·칸·문(바깥 둘레에만) 좌표. 좌표는 칩 몸체 왼쪽 위 기준.
    cell(정사각) 또는 cw·ch(납작한 층), round(웨이퍼: 둥근 몸체·원 밖 칸 뺌), sides(문을 둘 변 'nswe'), dl·dw(문 길이·폭)."""
    cols, rows = el.get("cols", 1), el.get("rows", 1)
    c = el.get("cell", 120)
    cw, ch = el.get("cw", c), el.get("ch", c)
    g, pad = el.get("gap", 10), el.get("pad", 26)
    W, Hh = cols * cw + (cols - 1) * g + 2 * pad, rows * ch + (rows - 1) * g + 2 * pad
    cells = [(pad + i * (cw + g), pad + j * (ch + g)) for j in range(rows) for i in range(cols)]
    if el.get("round"):   # 웨이퍼: 원 안에 드는 칸만
        rx, ry = W / 2 - pad * 0.4, Hh / 2 - pad * 0.4
        cells = [(x, y) for x, y in cells
                 if all(((xx - W / 2) / rx) ** 2 + ((yy - Hh / 2) / ry) ** 2 <= 1 for xx in (x, x + cw) for yy in (y, y + ch))]
    nd = el.get("doors", 0)   # 바깥 둘레의 칸 한 변마다 문 개수
    sides = el.get("sides", "nswe")
    doors = []
    for i in range(cols):
        for q in range(nd):
            x = pad + i * (cw + g) + cw * (q + 1) / (nd + 1)
            doors += [(sd, x, y) for sd, y in (("n", 0), ("s", Hh)) if sd in sides]
    for j in range(rows):
        for q in range(nd):
            y = pad + j * (ch + g) + ch * (q + 1) / (nd + 1)
            doors += [(sd, x, y) for sd, x in (("w", 0), ("e", W)) if sd in sides]
    dl = el.get("dl", 22)
    return {"W": W, "H": Hh, "cell": min(cw, ch), "cw": cw, "ch": ch, "cells": cells, "doors": doors,
            "dl": dl, "dw": el.get("dw", 12), "m": dl + 4}


TILE_COLORS = {"gold": TILE_FILL, "red": TILE_HOT, "blue": TILE_DOOR, "green": "#62C98A", "gray": "#5A606C", "dim": "#4A505C",
               "white": "#ECE8E0", "navy": "#5B7BC7"}


def _tc(c) -> str:
    return TILE_COLORS.get(c, c) if c else TILE_FILL


def _tiles_html(el: dict) -> tuple[str, float, float]:
    G = _tiles_geom(el)
    m, W, Hh, cw, ch = G["m"], G["W"], G["H"], G["cw"], G["ch"]
    body = el.get("body", TILE_BODY)
    rxb = min(W, Hh) / 2 if el.get("round") else 14
    parts = [f'<rect x="{m}" y="{m}" width="{W}" height="{Hh}" rx="{rxb}" fill="{body}" stroke="{TILE_LINE}" stroke-width="3"/>'] if body else []
    cols = []
    for n, col in el.get("fills") or []:
        cols += [_tc(col)] * n
    base = _tc(el.get("fill"))
    crx = min(cw, ch) / 2 if el.get("shape") == "circle" else min(8, min(cw, ch) / 4)
    for k, (x, y) in enumerate(G["cells"]):
        parts.append(f'<rect class="cl c{k}" x="{m + x}" y="{m + y}" width="{cw}" height="{ch}" rx="{crx}" fill="{cols[k] if k < len(cols) else base}" '
                     f'style="transform-box:fill-box;transform-origin:center"/>')
    dl, dw = G["dl"], G["dw"]
    dcol = _tc(el.get("door_color", "blue"))
    dop = 1 if el.get("doors_on") else 0
    for side, x, y in G["doors"]:
        if side in "ns":
            rx, ry, rw, rh = m + x - dw / 2, (m - dl if side == "n" else m + Hh), dw, dl
        else:
            rx, ry, rw, rh = (m - dl if side == "w" else m + W), m + y - dw / 2, dl, dw
        parts.append(f'<rect class="dr" x="{rx:.1f}" y="{ry:.1f}" width="{rw}" height="{rh}" rx="3" fill="{dcol}" opacity="{dop}"/>')
    sw, sh = W + 2 * m, Hh + 2 * m
    lab = el.get("label", "")
    lsz = el.get("size", 40)
    lw = paper.F(HEAVY, lsz).getlength(lab) + 10 if lab else 0
    inner = (f'<div style="display:flex;flex-direction:column;align-items:center;gap:10px">'
             f'<svg width="{sw:.0f}" height="{sh:.0f}" viewBox="0 0 {sw:.0f} {sh:.0f}" style="overflow:visible">{"".join(parts)}</svg>'
             + (f'<div class="lb" style="font-family:heavy;font-size:{lsz}px;color:#ECE8E0;white-space:nowrap;line-height:1.1">{H.escape(lab)}</div>' if lab else "")
             + '</div>')
    return inner, max(sw, lw), sh + (lsz * 1.1 + 10 if lab else 0)


def _tiles_body(bx: dict, el: dict) -> tuple[float, float, float, float]:
    """화면에서 칩 몸체(칸 사물의 네모)의 왼쪽·위·폭·높이 — 이름표 아래 공간을 뺀 위치."""
    G = _tiles_geom(el)
    top = bx["y"] - bx["h"] / 2 + G["m"]
    left = bx["x"] - G["W"] / 2
    return left, top, G["W"], G["H"]


SAFE_BOTTOM = 925   # 자막 상자(아래 여백 48 + 글자 52 + 테두리 14) 위쪽 약 953 — 장면 요소는 이 선 위에서 끝남


def _safe_pts(pts):
    return [[x, min(y, SAFE_BOTTOM - 10)] for x, y in pts]


def s_board(D, sc: dict, bt: list, dur: float):
    """자유 무대: 인물·소품 카드·글자·붓 선·화살표·금지 표시를 놓고, 박자마다 보이기·옮기기·강조·흐리게.

    els: {이름: {kind: person|card|img|text|arrow|brush|ban|dashed|tiles, x, y, ...}}
      tiles = 칸 사물(넓이·둘레·개수·층, styles/hybrid/scenes): cols·rows·cell(cw·ch)·doors·sides·round·shape·fills
    beats[].do: ["이름", {"move": "이름", "to": [x, y]}, {"hi": "이름"}, {"dim": "이름"}, {"hide": "이름"}, {"swap": "이름", "text": "새 글자"},
                 tiles 만: {"doors": "이름"}, {"paint": "이름", "from": i, "n": k, "color": c}, {"jam": "이름", "n": 점}, {"bridge": "이름", "to": "이름2"}]
    beats[].at: {"이름": "대사 속 단어"} — 그 단어를 말할 때
    """
    from . import motion2
    _head(D, sc)
    els = {k: dict(v) for k, v in sc.get("els", {}).items()}
    # 같은 줄(같은 y)의 카드는 같은 크기로 (2026-11-23 사용자: "네모가 크기가 제각각이기도 하고 살짝 커요")
    rows = {}
    for el in els.values():
        if el.get("kind") == "card" and "h" not in el:
            rows.setdefault(round(el.get("y", 0) / 40), []).append(el)
    for row in rows.values():
        rw = max(el.get("w", 180) for el in row)
        # 폭을 맞추다 이웃 카드와 겹치면 안 됨 (2026-11-23 사용자: "서로 겹치고 크기도 제각각") — 가장 좁은 간격에 맞춰 줄임
        xs = sorted(el.get("x", 0) for el in row)
        if len(xs) > 1:
            rw = min(rw, min(b - a for a, b in zip(xs, xs[1:])) - 28)
        for el in row:
            el["w"] = rw
        # 높이도 줄에서 가장 큰 카드에 맞춤 — 숫자(value) 있는 카드만 키가 커서 들쭉날쭉해 보이던 것
        rh = max(_el_html(D, sc, "_", el)[2] for el in row)
        for el in row:
            el["_minh"] = rh
    box = {}
    first = bt[0][0]
    # 1) 위치를 가진 요소는 미리 만들어 두고(숨김), 등장 시각에 나타낸다
    for key, el in els.items():
        if el.get("kind") in ("arrow", "brush", "ban", "dashed"):
            continue
        inner, w, h = _el_html(D, sc, key, el)
        x, y = el["x"], el["y"]
        x = min(max(x, w / 2 + 30), 1920 - w / 2 - 30)   # 화면 밖으로 나가지 않게 (2026-11-20 겹침 점검: 글꼴을 바꾸자 주석이 오른쪽 끝에서 잘림)
        if y + h / 2 > SAFE_BOTTOM:   # 자막 자리 위로 끌어올림 (2026-11-20 사용자: "자막이랑 영상 글씨가 겹치거나 … 잦습니다")
            y = SAFE_BOTTOM - h / 2
        i = D._id()
        D.items.append(f'<div id="{i}" style="position:absolute;left:{x - w / 2:.0f}px;top:{y - h / 2:.0f}px;opacity:0">{inner}</div>')
        box[key] = {"id": i, "x": x, "y": y, "w": w, "h": h}
    # 2) 박자별 동작
    shown = set()
    for k, (b, (t0, d)) in enumerate(zip(sc["beats"], bt)):
        words = b.get("at") or {}
        t = t0 + 0.15
        for act in b.get("do") or []:
            name = act if isinstance(act, str) else next((act[x] for x in ("move", "hi", "dim", "hide", "swap", "doors", "jam", "bridge", "paint") if x in act), None)
            if name in words and sc.get("_project_dir"):
                t = max(t0, motion2.row_time(sc, k, b, t0, d, words[name]) - 0.1)
            if isinstance(act, dict) and act.get("t") and sc.get("_project_dir"):   # 동작마다 자기 낱말 (같은 요소를 두 번 강조할 때)
                t = max(t0, motion2.row_time(sc, k, b, t0, d, act["t"]) - 0.1)
            el = els.get(name, {})
            bx = box.get(name)
            if isinstance(act, str):
                kind = el.get("kind")
                if bx:
                    frm = {"person": "opacity:0,y:40,scale:0.9", "text": "opacity:0,y:20"}.get(kind, "opacity:0,y:-34,scale:0.86")
                    _pop(D, bx["id"], t, frm, "opacity:1,y:0,scale:1", 0.42, "back.out(1.7)")
                    if kind == "tiles":   # 칸이 하나씩 차오름 — 개수가 곧 넓이
                        n = el.get("cols", 1) * el.get("rows", 1)
                        D.js.append(f'tl.fromTo("#{bx["id"]} .cl",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.32,'
                                    f'stagger:{min(0.28, 1.1 / max(n, 1)):.2f},ease:"back.out(2)"}},{t + 0.25:.2f});')
                    D.sfx.append(("click-soft" if kind != "text" else "pop", t))
                elif kind == "arrow":
                    a_, b_ = box.get(el["from"]), box.get(el["to"])
                    if a_ and b_:
                        import math
                        dx, dy = b_["x"] - a_["x"], b_["y"] - a_["y"]
                        L = math.hypot(dx, dy) or 1
                        ux, uy = dx / L, dy / L
                        # 화살표 끝은 상자(카드·글자) 가장자리에서 멈춤 — 방향에 따라 반폭·반높이 (2026-11-20 겹침 점검: '어디로?' 글자 안까지 들어감)
                        ra = min(abs(ux) * a_["w"] / 2 + abs(uy) * a_["h"] / 2, math.hypot(a_["w"], a_["h"]) / 2) + 22
                        rb = min(abs(ux) * b_["w"] / 2 + abs(uy) * b_["h"] / 2, math.hypot(b_["w"], b_["h"]) / 2) + 26
                        # 2026-11-30 사용자: "카드장면에서 화살표가 너무 뭉개지고 이상한데" — 카드가 가까우면 가장자리에서 자른 뒤 남는
                        # 길이가 거의 없거나 앞뒤가 뒤집혀(ra+rb > L) 짧은 갈고리가 됐고, 휘는 정도를 중심 거리(L)로 잡아 더 꼬였다.
                        # → 남는 길이(gap)로 휘기·머리 크기를 정하고, 짧으면 곧게, 너무 짧으면 그리지 않는다(카드 순서로 읽힘).
                        gap = L - ra - rb
                        if gap < 34:
                            continue
                        sx, sy, ex, ey = a_["x"] + ux * ra, a_["y"] + uy * ra, b_["x"] - ux * rb, b_["y"] - uy * rb
                        bend = el.get("bend", 0.12) if gap >= 150 else 0.0
                        cx, cy = (sx + ex) / 2 - uy * gap * bend, (sy + ey) / 2 + ux * gap * bend
                        col = "#B5302B" if el.get("color") == "red" else "#20242C"
                        _path_draw(D, f"M{sx:.0f} {sy:.0f} Q{cx:.0f} {cy:.0f} {ex:.0f} {ey:.0f}", col, 6, t, 0.45, "xink")
                        hx, hy = ex - cx, ey - cy
                        hl = math.hypot(hx, hy) or 1
                        hx, hy = hx / hl, hy / hl
                        hs = min(24.0, gap * 0.4)
                        hw = hs * 0.6
                        p1 = (ex - hx * hs - hy * hw, ey - hy * hs + hx * hw)
                        p2 = (ex - hx * hs + hy * hw, ey - hy * hs - hx * hw)
                        _path_draw(D, f"M{p1[0]:.0f} {p1[1]:.0f} L{ex:.0f} {ey:.0f} L{p2[0]:.0f} {p2[1]:.0f}", col, 6, t + 0.4, 0.12, "xink")
                        if el.get("label"):   # 곡선 꼭대기 바깥쪽
                            mx, my = 0.25 * sx + 0.5 * cx + 0.25 * ex, 0.25 * sy + 0.5 * cy + 0.25 * ey
                            sgn = -1 if bend >= 0 else 1
                            _txt(D, mx + uy * 46 * sgn, my - ux * 46 * sgn, el["label"], paper.PEN, el.get("size", 44),
                                 "#B5302B" if el.get("color") == "red" else INK, at=t + 0.3, pad=True)
                        D.sfx.append(("pencil", t))
                elif kind == "brush":
                    pts = _safe_pts(el["pts"])
                    dpath = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
                    w_ = el.get("width", 22)
                    _path_draw(D, dpath, "#8E2420", w_ + 6, t + 0.03, el.get("dur", 0.8), "xbrush", 0.6)
                    _path_draw(D, dpath, "#C2463C", w_, t, el.get("dur", 0.8), "xbrush")
                    D.sfx.append(("whoosh-short", t))
                elif kind == "ban":
                    x, y, r = el["x"], el["y"], el.get("r", 62)
                    circ = f"M{x} {y - r} A{r} {r} 0 1 1 {x - 0.1} {y - r}"
                    _path_draw(D, circ, "#7E1C18", 24, t + 0.02, 0.5, "xbrush", 0.55)
                    _path_draw(D, circ, "#C33A31", 17, t, 0.5, "xbrush")
                    q = r * 0.7
                    _path_draw(D, f"M{x - q} {y - q} L{x + q} {y + q}", "#C33A31", 17, t + 0.45, 0.22, "xbrush")
                    D.sfx.append(("pop", t))
                elif kind == "dashed":
                    (x0, y0), (x1, y1) = _safe_pts(el["pts"])
                    _dashed(D, x0, y0, x1, y1, "#20242C", t, el.get("width", 3), 0.5)
                shown.add(name)
            elif bx and "doors" in act and el.get("kind") == "tiles":
                # 문(데이터가 드나드는 가장자리)이 하나씩 켜짐 — 넓이가 4배여도 문은 둘레만큼만
                col = TILE_HOT if act.get("color", "red") == "red" else TILE_DOOR
                nd = len(_tiles_geom(el)["doors"]) or 1
                D.js.append(f'tl.fromTo("#{bx["id"]} .dr",{{opacity:0}},{{opacity:1,fill:"{col}",duration:.2,'
                            f'stagger:{min(0.12, 1.2 / nd):.3f}}},{t:.2f});')
                D.sfx.append(("click-soft", t))
            elif bx and "paint" in act and el.get("kind") == "tiles":
                # 칸 색을 바꿈 — 수요가 물량을 채움, 다른 쪽으로 끌려감, 한 대 더 (from 번째부터 n 칸)
                n_all = len(_tiles_geom(el)["cells"])
                i0 = act.get("from", 0)
                k = act.get("n", n_all - i0)
                sel = ",".join(f'#{bx["id"]} .c{q}' for q in range(i0, min(n_all, i0 + k)))
                if sel:
                    D.js.append(f'tl.to("{sel}",{{fill:"{_tc(act.get("color", "gold"))}",duration:.3,'
                                f'stagger:{min(0.12, 1.4 / max(k, 1)):.3f}}},{t:.2f});')
                    D.sfx.append(("click-soft", t))
            elif bx and "jam" in act and el.get("kind") == "tiles":
                # 칸마다 데이터 점이 가장 가까운 문으로 몰려 줄을 섬 — 계산은 빨라지는데 길목이 못 따라감
                import math
                G = _tiles_geom(el)
                L, T, _, _ = _tiles_body(bx, el)
                cw_, ch_ = G["cw"], G["ch"]
                doors = [(x, y) for _, x, y in G["doors"]]
                per = act.get("n", 4)
                used: dict = {}
                k_ = 0
                for (cx, cy) in G["cells"]:
                    ccx, ccy = cx + cw_ / 2, cy + ch_ / 2
                    for q in range(per):
                        kq = math.ceil(math.sqrt(per))   # 칸 안에 고르게 (칸 밖에서 출발하지 않게)
                        ox, oy = ((q % kq + 0.5) / kq - 0.5) * cw_ * 0.75, ((q // kq + 0.5) / kq - 0.5) * ch_ * 0.75
                        sx, sy = ccx + ox, ccy + oy
                        dx_, dy_ = min(doors, key=lambda p: (p[0] - sx) ** 2 + (p[1] - sy) ** 2) if doors else (sx, sy)
                        slot = used.get((dx_, dy_), 0)
                        used[(dx_, dy_)] = slot + 1
                        vx, vy = sx - dx_, sy - dy_
                        vl = math.hypot(vx, vy) or 1
                        qx, qy = dx_ + vx / vl * (16 + slot * 19), dy_ + vy / vl * (16 + slot * 19)
                        j = D._id()
                        D.items.append(f'<div id="{j}" style="position:absolute;left:{L + sx - 8:.0f}px;top:{T + sy - 8:.0f}px;width:16px;height:16px;'
                                       f'border-radius:50%;background:{_tc(act.get("color", "#F4F1EA"))};opacity:0;z-index:5"></div>')
                        tj = t + k_ * 0.05
                        D.js.append(f'tl.to("#{j}",{{opacity:1,duration:.15}},{tj:.2f});'
                                    f'tl.to("#{j}",{{x:{qx - sx:.0f},y:{qy - sy:.0f},duration:.9,ease:"power2.in"}},{tj + 0.15:.2f});')
                        k_ += 1
                D.js.append(f'tl.to("#{bx["id"]} .dr",{{opacity:.35,duration:.22,yoyo:true,repeat:5,ease:"sine.inOut"}},{t + 1.0:.2f});')
                D.sfx.append(("whoosh-short", t))
            elif bx and "bridge" in act and box.get(act.get("to")):
                # 두 칩을 바짝 붙이면 맞닿은 변 전체가 길목이 됨 — 마주 보는 변 사이에 연결선이 촘촘히
                b2 = box[act["to"]]
                e1, e2 = els[name], els[act["to"]]
                L1, T1, W1, H1 = _tiles_body(bx, e1) if e1.get("kind") == "tiles" else (bx["x"] - bx["w"] / 2, bx["y"] - bx["h"] / 2, bx["w"], bx["h"])
                L2, T2, W2, H2 = _tiles_body(b2, e2) if e2.get("kind") == "tiles" else (b2["x"] - b2["w"] / 2, b2["y"] - b2["h"] / 2, b2["w"], b2["h"])
                if L1 > L2:
                    L1, T1, W1, H1, L2, T2, W2, H2 = L2, T2, W2, H2, L1, T1, W1, H1
                xa, xb = L1 + W1, L2
                y0, y1 = max(T1, T2) + 14, min(T1 + H1, T2 + H2) - 14
                n = act.get("n", 10)
                for q in range(n):
                    yy = y0 + (y1 - y0) * q / max(n - 1, 1)
                    _path_draw(D, f"M{xa - 6:.0f} {yy:.0f} L{xb + 6:.0f} {yy:.0f}", "#62C98A", 7, t + q * 0.05, 0.25)
                D.sfx.append(("pencil", t))
            elif bx and "move" in act:
                tx, ty = act["to"]
                ox, oy = bx.get("x0", bx["x"]), bx.get("y0", bx["y"])
                D.js.append(f'tl.to("#{bx["id"]}",{{x:{tx - ox:.0f},y:{ty - oy:.0f},duration:{act.get("dur", 0.9)},'
                            f'ease:"power2.inOut"}},{t:.2f});')
                bx.setdefault("x0", ox), bx.setdefault("y0", oy)
                bx["x"], bx["y"] = tx, ty   # 뒤 동작(강조·화살표)은 옮긴 자리 기준
                D.sfx.append(("whoosh-short", t))
            elif bx and "hi" in act:
                j = D._id()
                pad = 16
                D.items.append(f'<div id="{j}" style="position:absolute;left:{bx["x"] - bx["w"] / 2 - pad:.0f}px;top:{bx["y"] - bx["h"] / 2 - pad:.0f}px;'
                               f'width:{bx["w"] + 2 * pad:.0f}px;height:{bx["h"] + 2 * pad:.0f}px;border:6px solid #C33A31;border-radius:14px;opacity:0"></div>')
                _pop(D, j, t, "opacity:0,scale:1.15", "opacity:1,scale:1", 0.35, "back.out(2)")
                D.js.append(f'tl.to("#{bx["id"]}",{{scale:1.06,duration:.18,yoyo:true,repeat:1}},{t:.2f});')
                bx.setdefault("hi_ids", []).append(j)   # 요소를 숨기면 강조 테두리도 같이 (2026-12-07: 질문을 숨긴 뒤 빨간 빈 상자만 남음)
            elif bx and "dim" in act:
                D.js.append(f'tl.to("#{bx["id"]}",{{opacity:.28,filter:"grayscale(1)",duration:.4}},{t:.2f});')
            elif bx and "hide" in act:
                D.js.append(f'tl.to("#{bx["id"]}",{{opacity:0,y:20,duration:.35}},{t:.2f});')
                for j in bx.get("hi_ids", []):
                    D.js.append(f'tl.to("#{j}",{{opacity:0,duration:.3}},{t:.2f});')
            elif bx and "swap" in act:
                D.js.append(f'tl.to("#{bx["id"]} div",{{opacity:0,duration:.15}},{t:.2f});'
                            f'tl.call(()=>{{(document.querySelector("#{bx["id"]} .lb")||document.querySelector("#{bx["id"]} div")).textContent={json_str(act["text"])}}},null,{t + 0.15:.2f});'
                            f'tl.to("#{bx["id"]} div",{{opacity:1,duration:.2}},{t + 0.16:.2f});')
            t += act.get("gap", 0.45) if isinstance(act, dict) else 0.45
    if sc.get("gapline"):   # 기존 장면 아래 빈자리에 시간 줄 하나 (설명 애니메이션 '살짝 더하기', 2026-11-24)
        from .mechanism import gapline
        gapline(D, sc, bt)
    if sc.get("flow"):   # 이미 그린 화살표 길을 따라 동전 하나가 돈다 ('살짝 더하기')
        from .mechanism import flowtoken
        flowtoken(D, sc, bt)


def json_str(x: str) -> str:
    import json
    return json.dumps(x, ensure_ascii=False)


def _dark_skin(D) -> bool:
    """theme light 의 바탕은 그래픽 팩(스킨) — 칠판·청사진처럼 어두운 스킨이면 글자·선도 밝게 (2026-11-20 샘플에서 먹색 글자가 묻힘).
    스킨의 글자색(palette.ink)이 밝으면 어두운 스킨으로 본다."""
    ink = str(((getattr(D, "skin", None) or {}).get("palette") or {}).get("ink", "#000000")).lstrip("#")
    try:
        r, g, b = (int(ink[k:k + 2], 16) for k in (0, 2, 4))
    except ValueError:
        return False
    return 0.299 * r + 0.587 * g + 0.114 * b > 150


def _themed(fn):
    def run(D, sc, bt, dur):
        fn(D, sc, bt, dur)
        th = sc.get("theme", "paper")
        th = "dark" if th == "light" and _dark_skin(D) else th
        _apply_theme(D, th)
        ink = getattr(D, "ink", None)
        if th == "dark" and ink:   # 장 표시(chapter_tag)는 스킨 먹색 — 어두운 무대에서 묻힘(대비 1.1:1, 2026-11-21) → 밝게
            D.items[:] = [x.replace(f"font-size:26px;color:{ink};", "font-size:26px;color:#ECE8E0;") for x in D.items]
            if hasattr(D, "hud"):
                D.hud[:] = [x.replace(f"font-size:26px;color:{ink};", "font-size:26px;color:#ECE8E0;") if isinstance(x, str) else x for x in D.hud]
        if th == "dark" or getattr(D, "dark_base", False):
            _contrast_qa(D, sc)
    run.__name__ = fn.__name__
    return run


def _lum(hexs: str) -> float:
    h = hexs.lstrip("#")
    c = [int(h[k:k + 2], 16) / 255 for k in (0, 2, 4)]
    c = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def _contrast_qa(D, sc: dict, bg: str = "#262931", need: float = 3.0) -> None:
    """어두운 무대 위 '맨 글자'(카드 밖 text 요소)의 대비를 실제 바탕색 기준으로 잰다 → layout_qa.json.
    2026-12-01: 남색(#23418C) 글자가 어두운 시장 바탕에 묻힌 것을 이미지로만 두 번 잡음 — 숫자로 먼저 잡게 (렌더 토큰 최적화 3단계).
    카드 안 글자는 밝은 카드 위라 빼고, font-family:heavy|pen 의 단독 글자 div 만 본다."""
    import re
    lb = _lum(bg)
    seen = set()
    for x in D.items:
        if not isinstance(x, str) or re.search(r"background|box-shadow|border-radius", x):   # 카드·상자 안 글자는 밝은 카드 위
            continue
        for fam, col, txt in re.findall(r'font-family:(heavy|pen);font-size:\d+px;color:(#[0-9A-Fa-f]{6});[^>]*>([^<]{1,60})<', x):
            lc = _lum(col)
            ratio = (max(lc, lb) + 0.05) / (min(lc, lb) + 0.05)
            if ratio < need and (col, txt) not in seen:
                seen.add((col, txt))
                D.qa.append(f"대비 {ratio:.1f}:1 (기준 {need}:1) — 장면 {sc.get('id')} 글자 '{txt.strip()[:24]}' 색 {col} 이 어두운 바탕 {bg} 에 묻힘 → color 를 빼거나 밝은 색으로")


def register():
    from . import hybrid
    for k, fn in (("afterline", s_afterline), ("spread", s_spread), ("share", s_share), ("motionboard", s_board)):
        hybrid.RENDER[k] = _themed(fn)
