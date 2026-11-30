"""말에 맞춰 움직이는 사물 애니메이션 (모션 무대, docs/25 §5) — 2026-11-13 사용자: "요약문 느낌이 아니라
빠른 템포로 폴더·스킬·스크립트 같은 것이 대본에 맞춰 애니메이션으로 생성되는 느낌".

박자의 낱말을 말하는 순간(받아쓰기 단어 시각) 사물이 생기고·열리고·날아가고·돈다. 훅 쇼츠(hookshort)·뉴스 데스크에서 같이 쓴다.

박자 대본:
  "motion": [
    {"t": "폴더", "do": "folder", "id": "f", "x": 540, "y": 760, "label": "스킬 폴더"},        # 폴더가 튀어나와 뚜껑이 열림
    {"t": "SKILL.md", "do": "file", "id": "doc", "from": "f", "x": 300, "y": 1080, "label": "SKILL.md"},   # 폴더에서 문서가 날아 나와 줄이 써짐
    {"t": "스크립트", "do": "gear", "id": "g", "from": "f", "x": 780, "y": 1080, "label": "스크립트"},      # 톱니가 날아 나와 계속 돎
    {"t": "클로드", "do": "icon", "id": "ai", "icon": "🤖", "x": 540, "y": 420, "label": "클로드"},          # 동그라미 아이콘이 튀어나옴
    {"t": "꺼내", "do": "arrow", "a": "f", "b": "ai"},                                          # 두 사물 사이에 화살표가 그려짐
    {"t": "19만", "do": "count", "id": "n", "value": "19만+", "x": 540, "y": 760, "label": "GitHub 별"},   # 숫자가 0에서 올라감
    {"t": "한 줄", "do": "type", "id": "cmd", "text": "/plugin marketplace add anthropics/skills", "x": 540, "y": 760},  # 터미널에 글자가 쳐짐
    {"t": "끝", "do": "check", "on": "cmd"},                                                    # 초록 체크 도장
    {"t": "디자인", "do": "pulse", "on": "ai"},                                                 # 한 번 커졌다 돌아옴
    {"t": "...", "do": "out", "on": "f"}                                                        # 사라짐
  ]
x·y 는 사물의 가운데 (화면 좌표). t 는 그 박자에서 말하는 낱말(없으면 박자 시작), delay 로 미세 조정.
"""
from __future__ import annotations

import html as H
import re

YEL = "#FFD84D"


def _js(v) -> str:
    """textContent 에 넣을 JS 문자열 — HTML 이스케이프를 하면 &#x27; 가 글자 그대로 보임 (2026-11-25)."""
    import json as _json
    return _json.dumps(str(v), ensure_ascii=False).replace("</", "<\\/")


def _e(s) -> str:
    return H.escape(str(s))


def _est(txt, px) -> float:
    return sum(px * (1.0 if ord(c) > 0x2E80 else 0.58) for c in str(txt))


def count_rect(m: dict) -> tuple:
    """숫자 카드(count)가 실제로 차지할 자리 (x, y, w, h) — 글자에 맞춘 너비 + 화면 안·자막 자리 위로 (2026-11-20 겹침 점검:
    너비를 넓히자 오른쪽 끝 카드가 화면 밖으로 잘림). 막대 장면이 이 자리를 비워 둘 때도 쓴다."""
    lab, val = m.get("label", ""), str(m.get("value", ""))
    w = max(m.get("w", 900), _est(lab, 38) + 64, _est(val, m.get("fs", 190)) * 0.95 + 64)
    h = m.get("h", 420)
    return clamp_box(m.get("x", 960), m.get("y", 540), w, h) + (w, h)


def clamp_box(x, y, w, h, safe_bottom: float = 925) -> tuple:
    x = min(max(x, w / 2 + 30), 1920 - w / 2 - 30)
    y = min(max(y, h / 2 + 60), safe_bottom - h / 2)
    return x, y


def word_time(words: list, say: str, target: str, dur: float) -> float:
    """박자 음성 받아쓰기(words)에서 target 을 말하기 시작하는 시각(박자 안 초). 못 찾으면 글자 위치 비율."""
    norm = lambda s: re.sub(r"[^0-9a-z가-힣]", "", s.lower())
    q = norm(target)
    if q:
        for w in words or []:
            nw = norm(w["word"])
            if nw and (q in nw or (len(nw) >= 2 and nw in q and q.startswith(nw))):
                return float(w["start"])
        pos = norm(say).find(q)
        if pos >= 0:
            return dur * pos / max(len(norm(say)), 1)
    return 0.0


class Stage:
    """사물들을 모아 HTML·GSAP 로 만든다. items(앞), js 에 붙여 쓴다."""

    def __init__(self, prefix: str, w: int = 1080, h: int = 1920, theme: dict | None = None):
        """theme: 영상의 그래픽 팩과 맞춤 (2026-11-13 사용자: 애니메이션 바탕·색이 기존 장면과 괴리) —
        icon_bg(아이콘 동그라미), ring(테두리), arrow(화살표), card(숫자 카드), card_ink, label(이름표 글자)."""
        self.p = prefix
        self.th = {"icon_bg": YEL, "ring": "", "arrow": YEL, "card": "rgba(246,244,238,.97)", "card_ink": "#111", "label": "#fff", **(theme or {})}
        self.w, self.h = w, h
        self.pos: dict = {}
        self.items: list = []
        self.svg: list = []
        self.js: list = []
        self.sfx: list = []

    def _box(self, el_id, x, y, w, h, inner, z=5):
        did = f"{self.p}_{el_id}"
        self.items.append(f'<div id="{did}" style="position:absolute;left:{x - w / 2:.0f}px;top:{y - h / 2:.0f}px;width:{w}px;height:{h}px;'
                          f'z-index:{z};opacity:0">{inner}</div>')
        self.pos[el_id] = (x, y, w, h)
        return did

    def _enter(self, did, t, frm=None, x=0, y=0):
        if frm and frm in self.pos:
            fx, fy, _, _ = self.pos[frm]
            self.js.append(f'tl.fromTo("#{did}",{{opacity:0,scale:0.25,x:{fx - x:.0f},y:{fy - y:.0f}}},'
                           f'{{opacity:1,scale:1,x:0,y:0,duration:0.45,ease:"back.out(1.6)"}},{t:.3f});')
            self.sfx.append(("whoosh-short", t))
        else:
            self.js.append(f'tl.fromTo("#{did}",{{opacity:0,scale:0.4,y:40}},{{opacity:1,scale:1,y:0,duration:0.38,ease:"back.out(2.2)"}},{t:.3f});')
            self.sfx.append(("pop", t))

    def add(self, m: dict, t: float, end: float):
        do = m["do"]
        if do == "count" and getattr(self, "clean", False):   # 깔끔한 모드(시장 기본, 2026-11-21 사용자): 상자 숫자 카드 → 상자 없는 지표
            m = dict(m, do="stat", fs=min(m.get("fs", 92), 92))
            do = "stat"
        x, y = m.get("x", 540), m.get("y", 760)
        lab = m.get("label", "")
        from . import mograph   # 모션그래픽 사물 (2026-11-23 사용자: "모션그래픽을 적극적으로")
        if do in mograph.KINDS:
            mograph.add(self, m, do, x, y, t, lab)
            return
        if do == "move":
            mograph.move(self, m, t)
            return
        lab_html = (f'<div style="position:absolute;left:-60px;right:-60px;bottom:-62px;text-align:center;white-space:nowrap;font-family:gx,sans-x;font-size:{m.get("lfs", 34)}px">'
                    f'<span style="display:inline-block;padding:2px 12px;border-radius:8px;background:rgba(10,12,16,.62);color:#F4F6FA">{_e(lab)}</span></div>') if lab else ""   # 바탕을 깔아 어떤 배경에서도 대비 확보 (2026-11-15 layout_qa 대비 2.19:1)
        if do == "folder":
            inner = (f'<div style="position:absolute;inset:0;perspective:700px">'
                     f'<div style="position:absolute;left:0;top:20px;width:124px;height:52px;background:#E9A92E;border-radius:14px 14px 0 0"></div>'
                     f'<div style="position:absolute;left:0;top:50px;right:0;bottom:0;background:#E9A92E;border-radius:0 18px 18px 18px"></div>'
                     f'<div style="position:absolute;left:22px;right:22px;top:64px;height:80px;background:#fff;border-radius:6px;opacity:.9"></div>'
                     f'<div class="lid" style="position:absolute;left:0;top:92px;right:0;bottom:0;background:#FFC94A;border-radius:12px 12px 18px 18px;'
                     f'transform-origin:50% 100%;box-shadow:0 -4px 10px rgba(0,0,0,.15)"></div></div>{lab_html}')
            did = self._box(m["id"], x, y, 360, 280, inner)
            self._enter(did, t)
            self.js.append(f'tl.to("#{did} .lid",{{rotateX:-58,duration:0.35,ease:"power2.out"}},{t + 0.45:.3f});')
        elif do == "file":
            lines = "".join(f'<div class="ln" style="height:12px;margin:14px 0 0;width:{w}%;background:#C9CED6;border-radius:6px;transform-origin:left center"></div>'
                            for w in (90, 70, 84, 55))
            inner = (f'<div style="position:absolute;inset:0;background:#fff;border-radius:14px;box-shadow:0 12px 30px rgba(0,0,0,.45);padding:22px 22px">'
                     f'<div style="font-family:gx,sans-x;font-size:38px;color:#111">{_e(m.get("title", lab or "문서"))}</div>{lines}'
                     f'<div style="position:absolute;right:0;top:0;width:44px;height:44px;background:linear-gradient(225deg,#E6E8EC 50%,transparent 50%)"></div></div>')
            did = self._box(m["id"], x, y, 290, 340, inner)
            self._enter(did, t, m.get("from"), x, y)
            self.js.append(f'tl.from("#{did} .ln",{{scaleX:0,duration:0.22,stagger:0.12,ease:"power1.out"}},{t + 0.35:.3f});')
        elif do == "gear":
            inner = (f'<div class="gr" style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:210px;'
                     f'filter:drop-shadow(0 10px 18px rgba(0,0,0,.45))">⚙️</div>{lab_html}')
            did = self._box(m["id"], x, y, 270, 270, inner)
            self._enter(did, t, m.get("from"), x, y)
            self.js.append(f'tl.fromTo("#{did} .gr",{{rotation:-120}},{{rotation:240,duration:1.0,ease:"power2.out"}},{t:.3f});')   # 한 바퀴 돌고 멈춤 (계속 돌면 산만)
        elif do == "icon":
            inner = (f'<div data-layout-ignore style="position:absolute;inset:0;border-radius:50%;background:{m.get("bg", self.th["icon_bg"])};{("border:5px solid " + self.th["ring"] + ";") if self.th["ring"] else ""}display:flex;align-items:center;'
                     f'justify-content:center;font-size:{m.get("size", 110)}px;color:#FFFFFF;box-shadow:0 12px 30px rgba(0,0,0,.45)">{_e(m.get("icon", "★"))}</div>{lab_html}')   # color: 이모지 글자색 기본 검정 → 대비 검사 오탐 (2026-11-15)
            did = self._box(m["id"], x, y, m.get("d", 240), m.get("d", 240), inner)
            self._enter(did, t, m.get("from"), x, y)
        elif do == "count":
            val = str(m.get("value", ""))
            num = re.sub(r"[^\d.]", "", val)
            inner = (f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;'
                     f'background:{self.th["card"]};border-radius:32px;box-shadow:0 20px 60px rgba(0,0,0,.5)">'
                     f'<div style="font-family:gr,sans;font-size:38px;color:{self.th["card_ink"]};opacity:.75;white-space:nowrap">{_e(lab)}</div>'
                     f'<div id="{self.p}_{m["id"]}_n" style="font-family:gx,sans-x;font-size:{m.get("fs", 190)}px;line-height:1.05;color:{self.th["card_ink"]}">{_e(val)}</div></div>')
            # 글자에 맞춘 너비 + 화면 안·자막 자리 위로 (2026-11-20 겹침 점검: '(계산)' 줄바꿈, 오른쪽 끝 잘림)
            x, y, cw, ch = count_rect(m)
            did = self._box(m["id"], x, y, cw, ch, inner)
            self._enter(did, t)
            mm = re.search(r"\d[\d,]*(\.\d+)?", val)
            if mm and len(re.findall(r"\d+(?:[.,]\d+)*", val)) == 1:   # 숫자가 둘 이상이면 세지 않음 (2026-11-30) · 앞뒤 글자는 그대로, 숫자만 0에서 올라감 (쉼표 유지) — 2026-11-13: '34,724억'이 '347244,724억'으로 깨짐
                core = mm.group(0)
                pre, post = val[:mm.start()], val[mm.end():]
                numv = core.replace(",", "")
                dec = len(numv.split(".")[1]) if "." in numv else 0
                fmt = (f'Number(o.v.toFixed({dec})).toLocaleString("en-US",{{minimumFractionDigits:{dec},maximumFractionDigits:{dec}}})'
                       if "," in core else f'o.v.toFixed({dec})')
                self.js.append(f'(function(){{var o={{v:0}};tl.to(o,{{v:{numv},duration:0.9,ease:"power2.out",onUpdate:function(){{'
                               f'document.getElementById("{self.p}_{m["id"]}_n").textContent={_js(pre)}+{fmt}+{_js(post)};}}}},{t + 0.1:.3f});}})();')
            # 반짝이는 별 몇 개 (숫자 강조) — 시장 채널은 끔 (v32, 2026-11-15 사용자: 과하고 분위기와 안 맞음)
            sc_ = cw / 900
            for k, (dx, dy) in [] if getattr(self, "no_sparkle", False) else enumerate(((-380 * sc_, -170 * sc_), (390 * sc_, -150 * sc_), (-330 * sc_, 170 * sc_), (360 * sc_, 180 * sc_))):
                sid = f"{did}_s{k}"
                self.items.append(f'<div id="{sid}" style="position:absolute;left:{x + dx - 30}px;top:{y + dy - 30}px;font-size:60px;opacity:0;z-index:6">✨</div>')
                self.js.append(f'tl.fromTo("#{sid}",{{opacity:0,scale:0.2}},{{opacity:1,scale:1.2,duration:0.25}},{t + 0.5 + k * 0.08:.3f});'
                               f'tl.to("#{sid}",{{opacity:0,duration:0.3}},{t + 1.0 + k * 0.08:.3f});')
        elif do == "stat":   # 상자 없는 지표 (2026-11-21 사용자: 숫자 카드가 "너무 싼티" — 얇은 강조 막대 + 작은 이름 + 큰 숫자 + 한 줄 설명)
            val, sub = str(m.get("value", "")), m.get("sub", "")
            fs = m.get("fs", 104)
            acc = m.get("color") or self.th.get("accent", self.th["arrow"])
            muted = self.th.get("muted", "#9AA4B2")
            if self.th.get("light_bg"):   # 밝은 바탕(종이·밝은 팩)에서는 옅은 회색이 묻힘 → 짙은 회색, 그림자 없음 (2026-11-21 대비 1.8:1)
                muted = "#4E525C"
            sw = max(_est(lab, 30) * 1.12, _est(val, fs) * 0.92, _est(sub, 28)) + 48
            sh = 58 + fs * 1.05 + (44 if sub else 0)
            x, y = clamp_box(m.get("x", 960), m.get("y", 540), sw, sh)
            did = f"{self.p}_{m['id']}"
            shadow = "" if self.th.get("light_bg") else "text-shadow:0 2px 14px rgba(0,0,0,.55);"
            # 원본 영상 위(bite·clip)에서는 바탕 없는 글자가 화면 글자·밝은 배경에 묻힘 → 어두운 판을 깔고 밝은 회색 (2026-11-24 메모리 2부 대비 2:1)
            plate = "background:rgba(10,12,16,.78);border-radius:10px;padding:8px 16px 8px 0;box-sizing:content-box;" if self.th.get("on_video") else ""
            if self.th.get("on_video"):
                muted = "#C9CED6"
            self.items.append(
                f'<div id="{did}" style="position:absolute;left:{x - sw / 2:.0f}px;top:{y - sh / 2:.0f}px;width:{sw:.0f}px;height:{sh:.0f}px;z-index:5;{plate}">'
                f'<div id="{did}_bar" style="position:absolute;left:0;top:6px;width:5px;height:{sh - 12:.0f}px;background:{acc};transform-origin:top"></div>'
                f'<div id="{did}_l" style="position:absolute;left:28px;top:0;font-family:gr,sans;font-size:30px;letter-spacing:.06em;color:{muted};white-space:nowrap;opacity:0;{shadow}">{_e(lab)}</div>'
                f'<div id="{did}_n" style="position:absolute;left:24px;top:46px;font-family:gx,sans-x;font-size:{fs}px;line-height:1.05;color:{acc};white-space:nowrap;opacity:0;{shadow}">{_e(val)}</div>'
                + (f'<div id="{did}_s" style="position:absolute;left:28px;top:{52 + fs * 1.05:.0f}px;font-family:gr,sans;font-size:28px;color:{muted};white-space:nowrap;opacity:0;{shadow}">{_e(sub)}</div>' if sub else "")
                + '</div>')
            self.pos[m["id"]] = (x, y, sw, sh)
            self.js.append(f'tl.fromTo("#{did}_bar",{{scaleY:0}},{{scaleY:1,duration:0.45,ease:"power3.out"}},{t:.3f});'
                           f'tl.fromTo("#{did}_l",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:0.4,ease:"power2.out"}},{t + 0.12:.3f});'
                           f'tl.fromTo("#{did}_n",{{opacity:0,y:18}},{{opacity:1,y:0,duration:0.5,ease:"power3.out"}},{t + 0.2:.3f});'
                           + (f'tl.fromTo("#{did}_s",{{opacity:0}},{{opacity:1,duration:0.4}},{t + 0.55:.3f});' if sub else ""))
            mm = re.search(r"\d[\d,]*(\.\d+)?", val)
            # 숫자가 둘 이상(예: 33·28·13%, 4.96 > 4.79)이면 세어 올리지 않음 — 첫 숫자만 0에서 올라가 1초 동안 틀린 숫자(19·28·13%)가 보였다 (2026-11-30 Fable)
            if mm and not m.get("static") and len(re.findall(r"\d+(?:[.,]\d+)*", val)) == 1:
                core = mm.group(0); pre, post = val[:mm.start()], val[mm.end():]
                numv = core.replace(",", ""); dec = len(numv.split(".")[1]) if "." in numv else 0
                fmt = (f'Number(o.v.toFixed({dec})).toLocaleString("en-US",{{minimumFractionDigits:{dec},maximumFractionDigits:{dec}}})'
                       if "," in core else f'o.v.toFixed({dec})')
                self.js.append(f'(function(){{var o={{v:0}};tl.to(o,{{v:{numv},duration:1.1,ease:"power2.out",onUpdate:function(){{'
                               f'document.getElementById("{did}_n").textContent={_js(pre)}+{fmt}+{_js(post)};}}}},{t + 0.2:.3f});}})();')
            self.sfx.append(("click-soft", t))
        elif do == "type":
            text = m.get("text", "")
            inner = (f'<div style="position:absolute;inset:0;background:#0D1117;border-radius:22px;border:2px solid #30363D;box-shadow:0 20px 60px rgba(0,0,0,.6);'
                     f'padding:70px 34px 30px">'
                     f'<div style="position:absolute;left:24px;top:22px;display:flex;gap:12px">'
                     f'<span style="width:20px;height:20px;border-radius:10px;background:#FF5F57"></span><span style="width:20px;height:20px;border-radius:10px;background:#FEBC2E"></span>'
                     f'<span style="width:20px;height:20px;border-radius:10px;background:#28C840"></span></div>'
                     f'<div style="font-family:monospace;font-size:40px;line-height:1.35;color:#7CFFB2;word-break:break-all">&gt; '
                     f'<span id="{self.p}_{m["id"]}_t"></span><span class="cur" style="background:#7CFFB2;color:#7CFFB2">_</span></div></div>')
            did = self._box(m["id"], x, y, 960, m.get("h", 300), inner)
            self._enter(did, t)
            dur = min(max(len(text) * 0.035, 0.6), 1.8)
            self.js.append(f'(function(){{var s={text!r};var o={{n:0}};tl.to(o,{{n:s.length,duration:{dur:.2f},ease:"none",onUpdate:function(){{'
                           f'document.getElementById("{self.p}_{m["id"]}_t").textContent=s.slice(0,Math.round(o.n));}}}},{t + 0.3:.3f});}})();')
            self.sfx.append(("click-soft", t + 0.3))
        elif do == "check":
            on = m.get("on")
            if on in self.pos:
                ox, oy, ow, oh = self.pos[on]
                cid = f"{self.p}_ck_{on}"
                self.items.append(f'<div id="{cid}" style="position:absolute;left:{ox + ow / 2 - 70:.0f}px;top:{oy - oh / 2 - 50:.0f}px;width:120px;height:120px;'
                                  f'border-radius:60px;background:#28C840;color:#fff;font-family:gx,sans-x;font-size:80px;display:flex;align-items:center;justify-content:center;'
                                  f'box-shadow:0 10px 24px rgba(0,0,0,.45);opacity:0;z-index:9">✓</div>')
                self.js.append(f'tl.fromTo("#{cid}",{{opacity:0,scale:2.2,rotation:-30}},{{opacity:1,scale:1,rotation:0,duration:0.3,ease:"power4.in"}},{t:.3f});')
                self.sfx.append(("pop", t + 0.28))
        elif do == "arrow":
            a, b = self.pos.get(m["a"]), self.pos.get(m["b"])
            if a and b:
                import math
                dx, dy = b[0] - a[0], b[1] - a[1]
                L = math.hypot(dx, dy) or 1
                ra, rb = min(a[2], a[3]) / 2 + 14, min(b[2], b[3]) / 2 + 22   # 사물 가장자리에서 가장자리로 (2026-11-13: 옆으로 놓인 사물 사이가 V 자로 그려짐)
                x1, y1 = a[0] + dx / L * ra, a[1] + dy / L * ra
                x2, y2 = b[0] - dx / L * rb, b[1] - dy / L * rb
                bend = min(80, L * 0.15)
                cx, cy = (x1 + x2) / 2 - dy / L * bend, (y1 + y2) / 2 + dx / L * bend
                aid = f"{self.p}_ar_{m['a']}_{m['b']}"
                col = self.th["arrow"]
                self.svg.append(f'<path id="{aid}" d="M{x1:.0f},{y1:.0f} Q{cx:.0f},{cy:.0f} {x2:.0f},{y2:.0f}" fill="none" stroke="{col}" stroke-width="10" '
                                f'stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" opacity="0"/>')
                # 화살촉은 선이 다 그려진 뒤에 (2026-11-13: 화살촉이 먼저 보여 빈 곳을 가리킴)
                ang = math.atan2(y2 - cy, x2 - cx)
                tip = [(x2 + 8 * math.cos(ang), y2 + 8 * math.sin(ang))] + [(x2 + 30 * math.cos(ang + s_), y2 + 30 * math.sin(ang + s_)) for s_ in (2.6, -2.6)]
                self.svg.append(f'<polygon id="{aid}_h" points="{" ".join(f"{px:.0f},{py:.0f}" for px, py in tip)}" fill="{col}" opacity="0"/>')
                dur_ = 0.45
                self.js.append(f'tl.set("#{aid}",{{opacity:1}},{t:.3f});tl.to("#{aid}",{{strokeDashoffset:0,duration:{dur_},ease:"power2.inOut"}},{t:.3f});'
                               f'tl.to("#{aid}_h",{{opacity:1,duration:0.08}},{t + dur_ - 0.04:.3f});')
                self.sfx.append(("whoosh-short", t))
        if do == "anchor":   # 보이지 않는 기준점 (기존 장면의 그림 위치) — 화살표·날아가기의 출발·도착점
            self.pos[m["id"]] = (x, y, m.get("w", 140), m.get("h", 140))
            return
        if do == "pulse" and m.get("on") in self.pos:
            self.js.append(f'tl.fromTo("#{self.p}_{m["on"]}",{{scale:1}},{{scale:1.18,duration:0.16,yoyo:true,repeat:1,ease:"power1.inOut"}},{t:.3f});')
        elif do == "out" and m.get("on") in self.pos:
            self.js.append(f'tl.to("#{self.p}_{m["on"]},#{self.p}_{m["on"]}_lb",{{opacity:0,scale:0.6,duration:0.25}},{t:.3f});')

    def finish(self, end: float, keep: bool = False) -> tuple[str, str]:
        """(HTML, JS) — 장면 끝에 모두 사라짐 (keep=True 면 남김)."""
        html = "".join(self.items)
        if self.svg:
            html += (f'<svg style="position:absolute;inset:0;width:100%;height:100%;z-index:4;pointer-events:none" viewBox="0 0 {self.w} {self.h}">'
                     f'<defs><marker id="{self.p}_head" markerWidth="6" markerHeight="6" refX="3" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="{self.th["arrow"]}"/></marker></defs>'
                     f'{"".join(self.svg)}</svg>')
        js = list(self.js)
        if not keep and (self.pos or self.svg):
            js.append(f'tl.to("[id^={self.p}_]",{{opacity:0,duration:0.15}},{end - 0.15:.3f});')
        return html, "\n".join(js)


def apply(D, sc: dict, bt: list, dur: float, w: int = 1920, h: int = 1080, keep: bool = True) -> None:
    """어느 장면이든 박자에 motion 이 있으면 그 장면 위에 '말에 맞춰 생기는 사물'을 겹친다 (요약 + 애니메이션 혼용, 2026-11-13 사용자).
    색은 그 장면의 그래픽 팩을 따른다."""
    if not any(b.get("motion") for b in sc.get("beats", [])):
        return
    from pathlib import Path
    from . import align
    pal = D.skin.get("palette", {})
    acc = pal.get("accent", YEL)
    if sc.get("theme") == "dark" and isinstance(acc, str) and acc.startswith("#") and len(acc) == 7:
        # 밝은 종이용 진한 강조색(예: #C2410C)은 어두운 무대에서 2.7:1 → 흰색을 35% 섞어 3:1 넘게 (2026-11-23)
        acc = "#" + "".join(f"{int(int(acc[i:i + 2], 16) * 0.65 + 255 * 0.35):02X}" for i in (1, 3, 5))
    stg = Stage(f"mo{sc['id']}", w, h, theme={"icon_bg": pal.get("card2", pal.get("card", "#1C2E47")), "ring": acc, "arrow": acc,
                                             "card": pal.get("card", "#16263C"), "card_ink": pal.get("ink", "#E8EEF6"), "label": pal.get("ink", "#E8EEF6"),
                                             "accent": acc, "muted": pal.get("muted", "#9AA4B2"),
                                             "on_video": sc.get("type") == "bite" or isinstance(sc.get("clip"), dict),
                                             "light_bg": sc.get("theme") != "dark" and sum(int((pal.get("base") or "#F3EFE6").lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)) > 450})
    # 설명 무대가 어두운 바탕(theme dark)이면 팩의 밝은 base 와 상관없이 어두운 바탕용 색 — 짙은 회색 이름이 묻혀 대비 1.8:1 (2026-11-23 오픈AI 심층)
    stg.no_sparkle = getattr(D, "no_zoom", False)
    stg.clean = getattr(D, "chart_clean", False)
    for k, (b, (t0, d)) in enumerate(zip(sc["beats"], bt)):
        if not b.get("motion"):
            continue
        wav = Path(sc["_project_dir"]) / "03_voice" / f"hb_{sc['id']:03d}_{k}.wav"
        try:
            ws = align.transcribe(wav, "ko")
        except Exception:  # noqa: BLE001
            ws = []
        for mv in b["motion"]:
            stg.add(mv, t0 + (word_time(ws, b["say"], mv["t"], d) if mv.get("t") else 0.0) + mv.get("delay", 0.0), dur)
    h_, j_ = stg.finish(dur, keep=keep)
    D.items.append(h_)
    D.js.append(j_)
    D.sfx += stg.sfx


def row_time(sc: dict, k: int, b: dict, t0: float, d: float, word: str) -> float | None:
    """체크리스트 줄 등: 그 박자에서 word 를 말하는 순간 (없으면 None)."""
    from pathlib import Path
    from . import align
    try:
        ws = align.transcribe(Path(sc["_project_dir"]) / "03_voice" / f"hb_{sc['id']:03d}_{k}.wav", "ko")
    except Exception:  # noqa: BLE001
        ws = []
    return t0 + word_time(ws, b["say"], word, d)
