"""검은 무대 (black-explainer) — 코딩애플식 개발 해설 편집 (docs/85, styles/black-explainer).

레퍼런스(코딩애플 2026-11 영상 2편, 프레임·대본·화면 변화 측정)에서 가져온 '구조와 기법'만 옮긴다.
대사·캐릭터·밈 이미지·로고는 가져오지 않는다 (AGENTS.md 스타일 규칙).

- 바탕은 완전한 검정 하나. 장식·질감·자막 없음 — 화면에는 '말하는 그 물건'만.
- 물건은 배경 없는 사물(노트북·서버·폰·AI 로봇·메일…)을 가운데에, 흰 손그림 전선으로 잇고, 흰 굵은 화살표로 흐름.
- 이름표는 흰 글씨 한두 단어, 강조는 파랑·주황·빨강 글씨 하나. 묶음은 얇은 흰 둥근 상자.
- 문서·메일·채팅 '캡처'는 창 모양 패널로 툭 띄우고, 숨은 곳은 빨간 손그림 상자로 짚는다.
- 반응 얼굴(직접 그린 낙서)로 박자마다 한 번씩 웃기게 — 남의 밈 짤 대신.
- 요소는 말하는 순간 '툭' 나타나고(0.2초, 튕김 없음) 앞 요소는 남는다(누적). 장면이 바뀌면 하드 컷.
  측정: 2~4초마다 요소 하나 추가, 10~20초마다 화면 전체 교체.

장면 형식 (hybrid.json):
  {"id": 1, "type": "blackstage", "subs": false,
   "els": {"me": {"kind": "obj", "obj": "laptop", "x": 560, "y": 540, "s": 300},
           "ai": {"kind": "obj", "obj": "robot", "x": 1360, "y": 540, "s": 300},
           "w1": {"kind": "wire", "from": "me", "to": "ai"},
           "t1": {"kind": "text", "x": 960, "y": 300, "text": "AI 비서", "size": 64, "color": "blue"}},
   "beats": [{"say": "...", "show": ["me", "ai"], "at": {"ai": "AI"}},
             {"say": "...", "show": ["w1"], "hide": ["t1"], "move": {"mail": [1200, 540]}},
             {"say": "...", "clear": true, "show": [...]}]}
  kind: obj · text · tag · note · box · wire · arrow · window · chat · code · mark · cross · face · img
        photo(emoji·labels·say) · shot(웹 캡처) · insert(갑툭튀 전체 화면, dur)
  박자: show · hide · clear · move · shake · strike(취소선) · punch(펀치 줌) · reveal(드래그 선택으로 숨은 글씨)
"""
from __future__ import annotations

import html as H
import math
import random

W, HH = 1920, 1080
COL = {"white": "#FFFFFF", "blue": "#5BB4FF", "orange": "#FFB23F", "red": "#FF5C5C", "green": "#5EE38B",
       "gray": "#9AA0A8", "yellow": "#FFE066"}


def _c(x) -> str:
    return COL.get(str(x), str(x)) if x else COL["white"]


def _e(s) -> str:
    return H.escape(str(s))


# ---------------------------------------------------------------- 사물 (직접 그린 무채색 '제품 사진' 느낌, 200x200)
def _g(uid: str, a: str, b: str, vert: bool = True) -> str:
    x2, y2 = ("0", "1") if vert else ("1", "0")
    return f'<linearGradient id="{uid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'


def obj_svg(name: str, uid: str) -> str:
    g = []
    if name == "laptop":
        g.append(f'<defs>{_g(uid+"a", "#2B3A55", "#0E1626")}{_g(uid+"b", "#E9ECEF", "#A9AFB7")}</defs>'
                 f'<rect x="30" y="40" width="140" height="92" rx="8" fill="#C9CDD3"/>'
                 f'<rect x="37" y="47" width="126" height="78" rx="3" fill="url(#{uid}a)"/>'
                 f'<rect x="47" y="58" width="60" height="6" rx="3" fill="#5BB4FF" opacity=".8"/>'
                 f'<rect x="47" y="72" width="90" height="5" rx="2.5" fill="#8FA3BF" opacity=".55"/>'
                 f'<rect x="47" y="84" width="76" height="5" rx="2.5" fill="#8FA3BF" opacity=".55"/>'
                 f'<path d="M14 136 H186 L176 152 H24 Z" fill="url(#{uid}b)"/>'
                 f'<rect x="84" y="136" width="32" height="4" rx="2" fill="#8C929A"/>')
    elif name == "phone":
        g.append(f'<defs>{_g(uid+"a", "#3B6FD8", "#7B4FD6")}</defs>'
                 f'<rect x="62" y="20" width="76" height="160" rx="14" fill="#1A1C20" stroke="#5A5F68" stroke-width="3"/>'
                 f'<rect x="68" y="30" width="64" height="140" rx="9" fill="url(#{uid}a)"/>'
                 f'<rect x="88" y="34" width="24" height="6" rx="3" fill="#111"/>'
                 f'<rect x="76" y="62" width="48" height="10" rx="5" fill="#fff" opacity=".85"/>'
                 f'<rect x="76" y="80" width="36" height="8" rx="4" fill="#fff" opacity=".5"/>')
    elif name == "server":
        g.append(f'<defs>{_g(uid+"a", "#4A4F57", "#1E2126")}</defs>'
                 f'<rect x="40" y="30" width="120" height="140" rx="10" fill="url(#{uid}a)"/>'
                 + "".join(f'<rect x="{52 + k * 26}" y="46" width="20" height="100" rx="3" fill="#15171A" stroke="#5D636C"/>'
                           f'<circle cx="{62 + k * 26}" cy="138" r="2.5" fill="#5EE38B"/>' for k in range(4))
                 + '<rect x="40" y="160" width="120" height="10" rx="4" fill="#2A2D32"/>')
    elif name == "robot":
        g.append(f'<defs>{_g(uid+"a", "#FFFFFF", "#C7CCD3")}{_g(uid+"b", "#DDE1E6", "#9EA5AE")}</defs>'
                 f'<line x1="100" y1="22" x2="100" y2="44" stroke="#C7CCD3" stroke-width="5"/>'
                 f'<circle cx="100" cy="20" r="8" fill="#5BB4FF"/>'
                 f'<rect x="44" y="44" width="112" height="84" rx="26" fill="url(#{uid}a)"/>'
                 f'<rect x="58" y="62" width="84" height="46" rx="18" fill="#12161D"/>'
                 f'<ellipse cx="82" cy="85" rx="9" ry="11" fill="#5BB4FF"/><ellipse cx="118" cy="85" rx="9" ry="11" fill="#5BB4FF"/>'
                 f'<rect x="64" y="134" width="72" height="44" rx="16" fill="url(#{uid}b)"/>'
                 f'<rect x="36" y="76" width="10" height="26" rx="5" fill="#AEB4BC"/><rect x="154" y="76" width="10" height="26" rx="5" fill="#AEB4BC"/>')
    elif name == "mail":
        g.append(f'<defs>{_g(uid+"a", "#FFFFFF", "#D9DDE2")}</defs>'
                 f'<rect x="24" y="52" width="152" height="100" rx="10" fill="url(#{uid}a)"/>'
                 f'<path d="M28 58 L100 112 L172 58" fill="none" stroke="#9AA0A8" stroke-width="5" stroke-linejoin="round"/>')
    elif name == "doc":
        g.append('<path d="M50 20 H126 L154 48 V180 H50 Z" fill="#F4F5F7"/><path d="M126 20 V48 H154" fill="#C9CDD3"/>'
                 + "".join(f'<rect x="64" y="{66 + k * 18}" width="{76 - (k % 3) * 14}" height="7" rx="3.5" fill="#A3A9B1"/>' for k in range(6)))
    elif name == "web":
        g.append('<rect x="18" y="36" width="164" height="128" rx="10" fill="#F4F5F7"/><rect x="18" y="36" width="164" height="22" rx="10" fill="#C9CDD3"/>'
                 '<circle cx="32" cy="47" r="4" fill="#FF5C5C"/><circle cx="45" cy="47" r="4" fill="#FFB23F"/><circle cx="58" cy="47" r="4" fill="#5EE38B"/>'
                 '<rect x="32" y="72" width="90" height="12" rx="4" fill="#3A3F48"/>'
                 + "".join(f'<rect x="32" y="{94 + k * 14}" width="{136 - (k % 2) * 30}" height="6" rx="3" fill="#A3A9B1"/>' for k in range(4)))
    elif name == "person":
        g.append(f'<defs>{_g(uid+"a", "#E3E6EA", "#9AA0A8")}</defs>'
                 f'<circle cx="100" cy="68" r="34" fill="url(#{uid}a)"/><path d="M40 182 C40 128 160 128 160 182 Z" fill="url(#{uid}a)"/>')
    elif name == "hacker":
        g.append(f'<defs>{_g(uid+"a", "#3A3F48", "#15171A")}</defs>'
                 f'<path d="M100 22 C58 22 46 62 50 100 L40 182 H160 L150 100 C154 62 142 22 100 22 Z" fill="url(#{uid}a)" stroke="#5A5F68" stroke-width="2"/>'
                 f'<ellipse cx="100" cy="88" rx="32" ry="38" fill="#08090B"/>'
                 f'<path d="M80 84 l14 6 M120 84 l-14 6" stroke="#FF5C5C" stroke-width="5" stroke-linecap="round"/>')
    elif name == "lock":
        g.append(f'<defs>{_g(uid+"a", "#F2C14E", "#B9862A")}</defs>'
                 f'<path d="M64 90 V66 a36 36 0 0 1 72 0 V90" fill="none" stroke="#C9CDD3" stroke-width="14"/>'
                 f'<rect x="46" y="88" width="108" height="86" rx="14" fill="url(#{uid}a)"/><circle cx="100" cy="124" r="10" fill="#5B4310"/>'
                 f'<rect x="96" y="128" width="8" height="24" rx="3" fill="#5B4310"/>')
    elif name == "bank":
        g.append('<path d="M100 22 L178 64 H22 Z" fill="#D9DDE2"/>' + "".join(f'<rect x="{38 + k * 34}" y="72" width="18" height="84" fill="#C2C7CE"/>' for k in range(5))
                 + '<rect x="24" y="158" width="152" height="18" rx="3" fill="#D9DDE2"/>')
    elif name == "folder":
        g.append(f'<defs>{_g(uid+"a", "#FFD66B", "#E0A92E")}</defs>'
                 f'<path d="M22 50 H80 L94 64 H178 V166 H22 Z" fill="#C9962A"/><rect x="22" y="72" width="156" height="94" rx="6" fill="url(#{uid}a)"/>')
    elif name == "key":
        g.append('<circle cx="62" cy="100" r="34" fill="none" stroke="#F2C14E" stroke-width="16"/>'
                 '<path d="M96 100 H176 M150 100 V128 M168 100 V122" stroke="#F2C14E" stroke-width="16" stroke-linecap="round"/>')
    elif name == "card":
        g.append(f'<defs>{_g(uid+"a", "#3B6FD8", "#1B2E6B", False)}</defs>'
                 f'<rect x="20" y="50" width="160" height="104" rx="12" fill="url(#{uid}a)"/><rect x="20" y="72" width="160" height="18" fill="#0C1430"/>'
                 f'<rect x="36" y="112" width="34" height="24" rx="4" fill="#F2C14E"/><rect x="84" y="122" width="78" height="8" rx="4" fill="#fff" opacity=".7"/>')
    elif name == "cloud":
        g.append('<path d="M56 146 a34 34 0 0 1 4 -68 a46 46 0 0 1 86 10 a30 30 0 0 1 2 58 Z" fill="#E9ECEF"/>')
    else:   # 모르는 이름: 물음표 상자
        g.append('<rect x="30" y="30" width="140" height="140" rx="18" fill="#2A2D32" stroke="#9AA0A8" stroke-width="4"/>'
                 '<text x="100" y="128" font-size="90" text-anchor="middle" fill="#9AA0A8" font-family="sans-serif">?</text>')
    return f'<svg viewBox="0 0 200 200" width="100%" height="100%" style="overflow:visible;filter:drop-shadow(0 10px 18px rgba(0,0,0,.6))">{"".join(g)}</svg>'


def face_svg(expr: str) -> str:
    """반응 낙서 얼굴 (직접 그린 것) — shock·smirk·sweat·cry·think."""
    st = 'fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"'
    head = f'<path d="M100 18 C150 16 182 54 180 102 C178 152 146 184 100 184 C52 184 20 150 20 100 C20 52 52 20 100 18 Z" {st}/>'
    eyes = {"shock": f'<circle cx="72" cy="84" r="12" {st}/><circle cx="128" cy="84" r="12" {st}/><ellipse cx="100" cy="140" rx="16" ry="22" {st}/>',
            "smirk": f'<path d="M58 84 h26 M116 84 h26" {st}/><path d="M70 136 C96 150 124 142 138 122" {st}/>',
            "sweat": f'<path d="M60 88 q12 -10 24 0 M116 88 q12 -10 24 0" {st}/><path d="M74 140 h52" {st}/>'
                     f'<path d="M160 50 q10 18 0 26 q-10 -8 0 -26 Z" fill="#5BB4FF" stroke="none"/>',
            "cry": f'<path d="M60 90 q12 8 24 0 M116 90 q12 8 24 0" {st}/><path d="M72 150 C90 130 112 130 128 150" {st}/>'
                   f'<path d="M70 98 v34 M130 98 v34" stroke="#5BB4FF" stroke-width="7" stroke-linecap="round"/>',
            "think": f'<circle cx="74" cy="86" r="6" fill="#fff"/><circle cx="126" cy="86" r="6" fill="#fff"/><path d="M80 140 q20 -8 40 4" {st}/>'
                     f'<text x="150" y="44" font-size="56" fill="#FFFFFF" font-family="sans-serif" font-weight="900">?</text>'}
    return f'<svg viewBox="0 0 200 200" width="100%" height="100%" style="overflow:visible">{head}{eyes.get(expr, eyes["shock"])}</svg>'


# ---------------------------------------------------------------- 요소 HTML
def _el(D, key: str, el: dict, pos: dict) -> tuple[str, str]:
    """요소 하나 → (html, 등장 방식). 위치(x,y)는 가운데 기준, pos 에 기록해 전선·표시가 찾게 한다."""
    k = el["kind"]
    x, y = float(el.get("x", W / 2)), float(el.get("y", HH / 2))
    i = f"bs_{key}"
    base = f'position:absolute;left:{x:.0f}px;top:{y:.0f}px;'
    if k in ("photo", "insert", "shot"):
        # 실사 사진 (병맛 장치): 이모지로 얼굴 가리기 · 사진 위에 밈식 글씨 붙이기 · 따옴표 대사 · 캡처 창(주소 줄)
        if k == "insert":   # 갑툭튀 전체 화면 컷 (검은 화면 가득, 위·아래 밈 글씨)
            w, h = W, HH
            x, y = W / 2, HH / 2
            base = f'position:absolute;left:{x:.0f}px;top:{y:.0f}px;z-index:40;background:#000;'
        else:
            w = float(el.get("w", 640))
            h = float(el.get("h", w * float(el.get("ratio", 0.66))))
        pos[key] = (x, y, w, h)
        fit = "contain" if k == "insert" else "cover"
        img = (f'<img src="assets/{_e(el["src"])}" style="position:absolute;left:0;top:{44 if k == "shot" else 0}px;width:100%;'
               f'height:{h - (44 if k == "shot" else 0):.0f}px;object-fit:{fit};object-position:{el.get("focus", "50% 50%")}">')
        over = ""
        for m in el.get("emoji", []):   # 얼굴 위 이모지 (x·y·s 는 사진 폭·높이 대비 비율)
            es = float(m.get("s", 0.2)) * w
            over += (f'<div style="position:absolute;left:{float(m["x"]) * w - es / 2:.0f}px;top:{float(m["y"]) * h - es / 2:.0f}px;'
                     f'font-size:{es * 0.86:.0f}px;line-height:1;font-family:\'Segoe UI Emoji\',\'Noto Color Emoji\',sans-serif">{m["e"]}</div>')
        for lb in el.get("labels", []):   # 사진 위에 붙인 글씨 (흰 글씨 + 검은 테두리, 밈식)
            fs = int(lb.get("size", 44))
            over += (f'<div style="position:absolute;left:{float(lb["x"]) * w:.0f}px;top:{float(lb["y"]) * h:.0f}px;transform:translate(-50%,-50%);'
                     f'white-space:nowrap;font-family:sans-x;font-size:{fs}px;color:{_c(lb.get("color"))};'
                     f'-webkit-text-stroke:{max(2, fs // 12)}px #000;paint-order:stroke fill">{_e(lb["text"])}</div>')
        for n, cap in enumerate(el.get("meme", [])):   # 전체 화면 컷의 위·아래 큰 글씨
            fs = int(el.get("msize", 84))
            over += (f'<div style="position:absolute;left:50%;{"top:40px" if n == 0 else "bottom:40px"};transform:translateX(-50%);white-space:nowrap;'
                     f'font-family:sans-x;font-size:{fs}px;color:#fff;-webkit-text-stroke:{fs // 10}px #000;paint-order:stroke fill">{_e(cap)}</div>')
        if k == "shot":   # 웹 캡처: 주소 줄 + 오른쪽 아래 출처
            over = (f'<div style="position:absolute;left:0;top:0;width:100%;height:44px;background:#E3E6EA;display:flex;align-items:center;padding:0 16px;gap:9px">'
                    + "".join(f'<span style="width:13px;height:13px;border-radius:50%;background:{c}"></span>' for c in ("#FF5C5C", "#FFB23F", "#5EE38B"))
                    + f'<span style="margin-left:14px;padding:3px 16px;border-radius:14px;background:#fff;font-family:sans;font-size:20px;color:#3A3F48">{_e(el.get("url", ""))}</span></div>' + over)
        say = ""
        if el.get("say"):   # 사진 속 사람이 하는 말 (따옴표, 사진 옆)
            side = el.get("say_side", "right")
            sx = f"left:{w + 24:.0f}px" if side == "right" else (f"right:{w + 24:.0f}px" if side == "left" else "left:50%;transform:translateX(-50%)")
            sy = f"top:{h * 0.35:.0f}px" if side in ("right", "left") else f"top:{h + 18:.0f}px"
            say = (f'<div style="position:absolute;{sx};{sy};white-space:nowrap;font-family:sans-x;font-size:{el.get("say_size", 44)}px;color:#fff">'
                   f'“{_e(el["say"])}”</div>')
        frame = ("box-shadow:0 18px 44px rgba(0,0,0,.75);" + ("outline:8px solid #fff;" if el.get("frame") == "white" else "")
                 + (f"transform:rotate({el['rot']}deg);" if el.get("rot") else "")) if k != "insert" else ""
        return (f'<div id="{i}" style="{base}width:{w:.0f}px;height:{h:.0f}px">'
                f'<div style="position:absolute;inset:0;overflow:hidden;border-radius:{8 if k == "shot" else 2}px;{frame}">{img}{over}</div>{say}</div>'), ("cut" if k == "insert" else "pop")
    if k == "note":   # 검은 꼬리표 (▼ 가리킴 · 짧은 의역 한마디) — 흰 테두리 없이 검은 바탕 흰 글씨
        size = int(el.get("size", 40))
        pos[key] = (x, y, len(str(el["text"])) * size * 0.9, size * 1.4)
        return (f'<div id="{i}" style="{base}white-space:nowrap;font-family:sans-x;font-size:{size}px;line-height:1.25;color:#fff;'
                f'background:#000;padding:4px 14px;border:2px solid #000">{_e(el["text"])}</div>'), "fade"
    if k in ("obj", "face", "img"):
        s = float(el.get("s", 260))
        pos[key] = (x, y, s, s)
        inner = (obj_svg(el.get("obj", ""), i) if k == "obj" else face_svg(el.get("expr", "shock")) if k == "face" else
                 f'<img src="assets/{_e(el["src"])}" style="width:100%;height:100%;object-fit:contain;filter:drop-shadow(0 10px 18px rgba(0,0,0,.6))">')
        lab = ""
        if el.get("label"):
            lab = (f'<div style="position:absolute;left:50%;top:{s + 14:.0f}px;transform:translateX(-50%);white-space:nowrap;font-family:sans-x;'
                   f'font-size:{el.get("lsize", 40)}px;color:{_c(el.get("lcolor"))}">{_e(el["label"])}</div>')
        return f'<div id="{i}" style="{base}width:{s:.0f}px;height:{s:.0f}px">{inner}{lab}</div>', "pop"
    if k in ("text", "tag"):
        size = int(el.get("size", 54))
        tw = len(str(el["text"])) * size * 0.9
        pos[key] = (x, y, tw, size * 1.3)
        sty = (f'background:#FFFFFF;color:#000;padding:6px 22px;border-radius:6px;' if k == "tag" else f'color:{_c(el.get("color"))};')
        return (f'<div id="{i}" style="{base}white-space:nowrap;font-family:{el.get("font", "sans-x")};font-size:{size}px;line-height:1.25;{sty}'
                f'text-align:center">{"<br>".join(_e(t) for t in str(el["text"]).split(chr(10)))}'
                f'<div id="{i}_s" style="position:absolute;left:-4%;top:52%;width:108%;height:{max(4, size // 11)}px;background:{_c(el.get("scolor", "red"))};'
                f'transform-origin:left center"></div></div>'), "fade"
    if k == "box":
        w, h = float(el["w"]), float(el["h"])
        pos[key] = (x, y, w, h)
        return (f'<div id="{i}" style="{base}width:{w:.0f}px;height:{h:.0f}px;border:3px solid {_c(el.get("color"))};border-radius:18px"></div>'), "fade"
    if k in ("window", "chat", "code"):
        w, h = float(el.get("w", 760)), float(el.get("h", 460))
        pos[key] = (x, y, w, h)
        dark = k in ("chat", "code") or el.get("theme") == "dark"
        bg, fg, bar = ("#1C1F24", "#E6E8EB", "#2A2E35") if dark else ("#FFFFFF", "#1E2229", "#E3E6EA")
        head = (f'<div style="height:44px;background:{bar};display:flex;align-items:center;gap:9px;padding:0 16px">'
                + "".join(f'<span style="width:13px;height:13px;border-radius:50%;background:{c}"></span>' for c in ("#FF5C5C", "#FFB23F", "#5EE38B"))
                + f'<span style="margin-left:14px;font-family:sans-x;font-size:22px;color:{"#AEB4BC" if dark else "#5A5F68"}">{_e(el.get("title", ""))}</span></div>')
        body = ""
        if k == "window":
            for n, ln in enumerate(el.get("lines", [])):
                faint = isinstance(ln, dict)
                t = ln["text"] if faint else ln
                st = (f'color:{ln.get("color", "#E9EBEE")};font-size:{ln.get("size", 20)}px;' if faint else f'color:{fg};font-size:{34 if n == 0 else 30}px;')
                body += f'<div id="{i}_l{n}" style="font-family:{"sans-x" if n == 0 else "sans"};{st}margin:0 0 14px;white-space:nowrap;display:table;padding:0 4px">{_e(t)}</div>'
        elif k == "chat":
            for n, m in enumerate(el.get("msgs", [])):
                me = m.get("who") == "user"
                body += (f'<div id="{i}_l{n}" style="display:flex;justify-content:{"flex-end" if me else "flex-start"};margin:0 0 16px">'
                         f'<div style="max-width:78%;padding:14px 22px;border-radius:22px;font-family:sans;font-size:27px;line-height:1.35;'
                         f'background:{"#3B6FD8" if me else "#2F343C"};color:{m.get("color", "#FFFFFF")}">{_e(m["text"])}</div></div>')
        else:
            for n, ln in enumerate(el.get("lines", [])):
                body += (f'<div id="{i}_l{n}" style="font-family:Consolas,\'Courier New\',monospace;font-size:28px;color:{_c(ln.get("color", "#D4D7DC")) if isinstance(ln, dict) else "#D4D7DC"};'
                         f'white-space:pre;margin:0 0 8px">{_e(ln["text"] if isinstance(ln, dict) else ln)}</div>')
        return (f'<div id="{i}" style="{base}width:{w:.0f}px;height:{h:.0f}px;background:{bg};border-radius:14px;overflow:hidden;'
                f'box-shadow:0 20px 50px rgba(0,0,0,.7),0 0 0 1px rgba(255,255,255,.12)">{head}<div style="padding:26px 30px">{body}</div></div>'), "panel"
    if k in ("mark", "cross"):
        w, h = float(el.get("w", 300)), float(el.get("h", 80))
        pos[key] = (x, y, w, h)
        rnd = random.Random(hash(key) & 0xffff)
        col = _c(el.get("color", "red"))
        if k == "mark":   # 손그림 상자 (두 번 덧그린 듯)
            p = []
            for r in range(2):
                j = lambda: rnd.uniform(-7, 7)  # noqa: E731
                p.append(f'M{6 + j()} {6 + j()} L{w - 6 + j()} {6 + j()} L{w - 6 + j()} {h - 6 + j()} L{6 + j()} {h - 6 + j()} Z')
            d = " ".join(p)
        else:
            d = f"M10 10 L{w - 10} {h - 10} M{w - 10} 10 L10 {h - 10}"
        return (f'<div id="{i}" style="{base}width:{w:.0f}px;height:{h:.0f}px"><svg width="{w:.0f}" height="{h:.0f}" style="overflow:visible">'
                f'<path id="{i}_p" d="{d}" fill="none" stroke="{col}" stroke-width="{7 if k == "mark" else 16}" stroke-linecap="round" stroke-linejoin="round" '
                f'pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg></div>'), "draw"
    raise ValueError(f"blackstage: 모르는 kind {k}")


def _anchor(pos: dict, ref, other) -> tuple[float, float]:
    """전선·화살표 끝: 요소 이름이면 그 요소 가장자리(상대 쪽), [x,y] 면 그 점."""
    if isinstance(ref, (list, tuple)):
        return float(ref[0]), float(ref[1])
    x, y, w, h = pos[ref]
    ox, oy = (other if isinstance(other, (list, tuple)) else pos[other][:2])
    dx, dy = float(ox) - x, float(oy) - y
    if abs(dx) * h > abs(dy) * w:
        return x + math.copysign(w / 2 + 14, dx), y + dy * (w / 2) / max(abs(dx), 1) * 0.5
    return x + dx * (h / 2) / max(abs(dy), 1) * 0.5, y + math.copysign(h / 2 + 14, dy)


def _wire_d(a, b, seed: int, loop: bool) -> str:
    """흰 손그림 전선: 살짝 휘고(수직 방향 처짐) 작은 흔들림, loop 면 가운데 한 바퀴."""
    rnd = random.Random(seed)
    (x0, y0), (x1, y1) = a, b
    L = math.hypot(x1 - x0, y1 - y0) or 1
    nx, ny = -(y1 - y0) / L, (x1 - x0) / L
    sag = rnd.uniform(0.12, 0.22) * L * rnd.choice((-1, 1))
    pts = []
    for k in range(25):
        t = k / 24
        off = sag * math.sin(math.pi * t) + rnd.uniform(-3, 3)
        pts.append((x0 + (x1 - x0) * t + nx * off, y0 + (y1 - y0) * t + ny * off))
    if loop:   # 가운데 작은 고리
        cx, cy = pts[12]
        r = 26
        ring = [(cx + r * math.sin(2 * math.pi * u / 16) + nx * r * (1 - math.cos(2 * math.pi * u / 16)) * 0,
                 cy - r * (1 - math.cos(2 * math.pi * u / 16))) for u in range(17)]
        pts = pts[:12] + ring + pts[13:]
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for k in range(1, len(pts) - 1):
        mx, my = (pts[k][0] + pts[k + 1][0]) / 2, (pts[k][1] + pts[k + 1][1]) / 2
        d += f" Q{pts[k][0]:.1f} {pts[k][1]:.1f} {mx:.1f} {my:.1f}"
    return d + f" L{pts[-1][0]:.1f} {pts[-1][1]:.1f}"


# ---------------------------------------------------------------- 장면
def s_blackstage(D, sc: dict, bt: list, dur: float):
    from . import motion2
    D.media.insert(0, f'<div style="position:absolute;left:0;top:0;width:{W}px;height:{HH}px;background:#000"></div>')
    D.css.append("html,body{background:#000!important}")
    els = sc.get("els", {})
    work, proj = getattr(D, "_work", None), sc.get("_project_dir")
    if work is not None and proj:   # 실사 사진·캡처는 프로젝트 04_assets/ 아래에서 장면 작업 폴더로
        import shutil
        from pathlib import Path
        for el in els.values():
            if el.get("src"):
                src, dst = Path(proj) / "04_assets" / el["src"], Path(work) / "assets" / el["src"]
                if src.exists() and not dst.exists():
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy(src, dst)
    pos: dict = {}
    kinds: dict = {}
    # 1) 위치가 있는 요소부터 HTML (전선·화살표는 끝점이 필요해서 뒤에)
    for key, el in els.items():
        if el["kind"] in ("wire", "arrow"):
            continue
        h, how = _el(D, key, el, pos)
        D.items.append(h)
        kinds[key] = how
        D.js.append(f'tl.set("#bs_{key}",{{xPercent:-50,yPercent:-50,opacity:0}},0);')
        if el["kind"] == "text":   # 취소선은 처음엔 길이 0 (CSS transform 대신 GSAP 로 — 렌더 도구 경고)
            D.js.append(f'tl.set("#bs_{key}_s",{{scaleX:0}},0);')
    for key, el in els.items():
        if el["kind"] not in ("wire", "arrow"):
            continue
        a = _anchor(pos, el["from"], el["to"])
        b = _anchor(pos, el["to"], el["from"])
        col = _c(el.get("color"))
        if el["kind"] == "wire":
            d = _wire_d(a, b, sum(map(ord, key)), bool(el.get("loop")))
            D.svg.append(f'<path id="bs_{key}" d="{d}" fill="none" stroke="{col}" stroke-width="{el.get("width", 5)}" stroke-linecap="round" '
                         f'pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>')
        else:   # 굵은 흰 화살표 (몸통 + 삼각 머리)
            (x0, y0), (x1, y1) = a, b
            L = math.hypot(x1 - x0, y1 - y0) or 1
            ux, uy = (x1 - x0) / L, (y1 - y0) / L
            hx, hy = x1 - ux * 34, y1 - uy * 34
            D.svg.append(f'<g id="bs_{key}" opacity="0"><path id="bs_{key}_b" d="M{x0:.0f} {y0:.0f} L{hx:.0f} {hy:.0f}" stroke="{col}" stroke-width="{el.get("width", 14)}" '
                         f'pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
                         f'<path id="bs_{key}_h" d="M{x1:.0f} {y1:.0f} L{hx - uy * 26:.0f} {hy + ux * 26:.0f} L{hx + uy * 26:.0f} {hy - ux * 26:.0f} Z" fill="{col}" opacity="0"/></g>')
        kinds[key] = el["kind"]
    # 2) 박자별 등장·퇴장·이동
    shown: list = []
    for k, (b, (t0, d)) in enumerate(zip(sc["beats"], bt)):
        if b.get("clear"):   # 화면 전체 교체 (하드 컷 느낌: 한 프레임에 사라짐)
            for key in shown:
                D.js.append(f'tl.set("#bs_{key}",{{opacity:0}},{t0:.2f});')
            shown = []
        for key in b.get("hide", []):
            D.js.append(f'tl.to("#bs_{key}",{{opacity:0,duration:0.15}},{t0:.2f});')
            if key in shown:
                shown.remove(key)
        words = b.get("at") or {}
        for n, key in enumerate(b.get("show", [])):
            t = t0 + 0.1 + n * 0.45
            if words.get(key) and sc.get("_project_dir"):
                rt = motion2.row_time(sc, k, b, t0, d, words[key])
                if rt is not None:
                    t = max(t0, rt - 0.08)
            how = kinds[key]
            if how == "pop":
                D.js.append(f'tl.fromTo("#bs_{key}",{{opacity:0,scale:0.88}},{{opacity:1,scale:1,duration:0.2,ease:"power2.out"}},{t:.2f});')
            elif how == "fade":
                D.js.append(f'tl.fromTo("#bs_{key}",{{opacity:0}},{{opacity:1,duration:0.15}},{t:.2f});')
            elif how == "panel":
                D.js.append(f'tl.fromTo("#bs_{key}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.25,ease:"power2.out"}},{t:.2f});')
                el = els[key]
                rows = len(el.get("lines", el.get("msgs", [])))
                step = float(el.get("step", 0.5 if el["kind"] != "window" else 0.0))
                if step:   # 채팅·코드 줄은 하나씩
                    for r in range(rows):
                        D.js.append(f'tl.fromTo("#bs_{key}_l{r}",{{opacity:0}},{{opacity:1,duration:0.15}},{t + 0.25 + r * step:.2f});')
            elif how == "draw":
                D.js.append(f'tl.set("#bs_{key}",{{opacity:1}},{t:.2f});tl.to("#bs_{key}_p",{{strokeDashoffset:0,duration:0.35,ease:"power1.inOut"}},{t:.2f});')
            elif how == "wire":
                D.js.append(f'tl.to("#bs_{key}",{{strokeDashoffset:0,duration:0.5,ease:"power1.inOut"}},{t:.2f});')
            elif how == "cut":   # 갑툭튀: 한 프레임에 나타나고, dur 초(기본 박자 끝) 뒤 한 프레임에 사라짐
                D.js.append(f'tl.set("#bs_{key}",{{opacity:1}},{t:.2f});')
                end = t + float(els[key].get("dur", 0)) if els[key].get("dur") else t0 + d + 0.1
                D.js.append(f'tl.set("#bs_{key}",{{opacity:0}},{end:.2f});')
                continue   # 화면에 남지 않으니 shown 에 넣지 않음
            elif how == "arrow":
                D.js.append(f'tl.set("#bs_{key}",{{opacity:1}},{t:.2f});tl.to("#bs_{key}_b",{{strokeDashoffset:0,duration:0.3}},{t:.2f});'
                            f'tl.to("#bs_{key}_h",{{opacity:1,duration:0.1}},{t + 0.27:.2f});')
            shown.append(key)
        for key, xy in (b.get("move") or {}).items():   # 물건이 옮겨 감 (메일이 AI 에게 등)
            x0, y0 = pos[key][:2]
            D.js.append(f'tl.to("#bs_{key}",{{x:{xy[0] - x0:.0f},y:{xy[1] - y0:.0f},duration:0.6,ease:"power2.inOut"}},{t0 + 0.15:.2f});')
        for key in b.get("strike", []):   # 취소선 (틀린 말·실패)
            D.js.append(f'tl.to("#bs_{key}_s",{{scaleX:1,duration:0.25,ease:"power1.out"}},{t0 + 0.2:.2f});')
        for key in b.get("punch", []):   # 펀치 줌: 툭 커졌다 머묾 (농담 강조)
            D.js.append(f'tl.to("#bs_{key}",{{scale:1.1,duration:0.12,ease:"power2.out"}},{t0 + 0.1:.2f});')
        for ref in b.get("reveal", []):   # 드래그 선택: 창의 줄이 위에서부터 파랗게 선택되며 숨은 글씨가 드러남
            key = ref.split(":")[0]
            rows = len(els[key].get("lines", []))
            for r in range(rows):
                ln = els[key]["lines"][r]
                fs = ",fontSize:20" if isinstance(ln, dict) else ""
                D.js.append(f'tl.to("#bs_{key}_l{r}",{{backgroundColor:"#2F6BFF",color:"#FFFFFF"{fs},duration:0.05}},{t0 + 0.15 + r * 0.12:.2f});')
        for key in b.get("shake", []):   # 놀람: 살짝 흔들기
            D.js.append(f'tl.fromTo("#bs_{key}",{{rotation:-4}},{{rotation:4,duration:0.07,repeat:5,yoyo:true,ease:"none"}},{t0 + 0.1:.2f});'
                        f'tl.set("#bs_{key}",{{rotation:0}},{t0 + 0.5:.2f});')


def register():
    from . import hybrid
    hybrid.RENDER["blackstage"] = s_blackstage
