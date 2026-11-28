"""글자 겹침 검사 — 렌더된 장면 HTML 을 박자 끝마다 멈춰 놓고, 보이는 글자 상자끼리·자막 자리와 겹치는지 실제 위치로 잰다.

2026-11-20 사용자: "자막이랑 영상 글씨가 겹치거나 전체적으로 글씨들이 겹치는 경우가 잦습니다."
layout_qa.json(렌더 전 자체 점검)은 자막 자리를 모르고, 화면에 실제로 그려진 글자 크기도 모른다 → 렌더된 HTML 로 잰다.

    python scripts/overlap_scan.py <프로젝트> [--scenes 6,11]     (hybrid 렌더 끝에 자동으로 돎 → 05_edit/overlap_qa.json)

자막 자리: subs.ass 의 Sub 스타일(글자 크기·아래 여백·상자 테두리)로 한 줄 자막 상자 위쪽 y 를 계산 (기본 약 y 940 아래).
판정: ① 글자 상자 두 개가 겹치는 넓이가 작은 쪽의 12% 이상 ② 글자 상자 아래쪽이 자막 위쪽보다 아래 (출처 줄·자막 자체 제외).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def _pd(project: str) -> Path:
    """프로젝트 이름이면 저장소 projects/ 아래, 경로면 그 폴더 (저장소 밖에서 렌더한 프로젝트도 점검)."""
    q = Path(project)
    return q if q.is_absolute() and q.exists() else ROOT / "projects" / project

JS = r"""
(t) => {
  const tl = window.__timelines && window.__timelines.main;
  if (tl) { tl.seek(t, false); }
  const out = [];
  const op = (el) => { let o = 1; for (let e = el; e && e.nodeType === 1; e = e.parentElement) {
      const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return 0; o *= parseFloat(cs.opacity || '1'); } return o; };
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const seen = new Set();
  while (walker.nextNode()) {
    const n = walker.currentNode; const s = n.textContent.replace(/\s+/g, ' ').trim();
    if (!s) continue;
    let el = n.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('script,style')) continue;
    const r = document.createRange(); r.selectNodeContents(n); const b = r.getBoundingClientRect();
    if (b.width < 4 || b.height < 4) continue;
    const o = op(el); if (o < 0.15) continue;
    seen.add(el);
    out.push({text: s.slice(0, 40), x: b.left, y: b.top, w: b.width, h: b.height, o: +o.toFixed(2),
              label: !!el.closest('.lbl,[data-role=label]') || (b.top < 50), _el: el});
  }
  // 보이는 상자: overflow 로 잘리는 조상(창·액자) 밖은 안 보이므로 뺀다 (2026-11-29: 카드 아래 3D 창 inset3d 의 영상이 창보다 커서 오탐)
  const clipR = (el, b) => { let x1 = b.left, y1 = b.top, x2 = b.right, y2 = b.bottom;
    for (let e = el.parentElement; e && e.nodeType === 1 && e !== document.body; e = e.parentElement) {
      const cs = getComputedStyle(e);
      if (/(hidden|clip)/.test(cs.overflow + cs.overflowX + cs.overflowY)) { const r = e.getBoundingClientRect();
        x1 = Math.max(x1, r.left); y1 = Math.max(y1, r.top); x2 = Math.min(x2, r.right); y2 = Math.min(y2, r.bottom); } }
    return {left: x1, top: y1, width: Math.max(0, x2 - x1), height: Math.max(0, y2 - y1)}; };
  // 카드·사진 상자: 바탕색·그림자가 있거나 그림인 요소 (화면 전체 바탕은 뺌)
  const boxes = [];
  for (const el of document.querySelectorAll('#root *')) {
    if (el.matches('script,style,span,svg *')) continue;
    const cs = getComputedStyle(el);
    const solid = (cs.backgroundColor && !/rgba\(\d+, \d+, \d+, 0\)|transparent/.test(cs.backgroundColor)) || cs.boxShadow !== 'none' || el.tagName === 'IMG' || el.tagName === 'VIDEO';
    if (!solid) continue;
    const b = clipR(el, el.getBoundingClientRect());
    if (b.width < 40 || b.height < 30 || (b.width > 1500 && b.height > 800)) continue;
    if (op(el) < 0.15) continue;
    boxes.push({el, x: b.left, y: b.top, w: b.width, h: b.height});
  }
  for (const it of out) {
    it.cover = [];
    for (const bx of boxes) {
      if (bx.el.contains(it._el) || it._el.contains(bx.el)) continue;
      const ix = Math.max(0, Math.min(it.x + it.w, bx.x + bx.w) - Math.max(it.x, bx.x));
      const iy = Math.max(0, Math.min(it.y + it.h, bx.y + bx.h) - Math.max(it.y, bx.y));
      const f = ix * iy / (it.w * it.h);
      if (ix * iy < 60) continue;
      // 글자 위 여러 점에서 맨 위에 보이는 것이 이 카드면 '가려짐'
      let hidden = false;
      const cx = (Math.max(it.x, bx.x) + Math.min(it.x + it.w, bx.x + bx.w)) / 2;   // 겹친 부분 가운데도 본다
      for (const px of [it.x + it.w * 0.1, it.x + it.w * 0.5, it.x + it.w * 0.9, cx]) {
        const top = document.elementFromPoint(px, it.y + it.h / 2);
        if (top && (bx.el === top || bx.el.contains(top)) && !(it._el === top || it._el.contains(top) || top.contains(it._el))) { hidden = true; break; }
      }
      // 카드 위에 온전히 얹힌 글자(f ≥ 0.9)는 정상, 가장자리에 걸치면(0.2~0.9) 문제
      const marker = !hidden && bx.h < it.h * 1.6;   // 글자 뒤에 깐 형광펜 강조 — 글자가 위에 보이면 정상
      if (hidden || (f >= 0.2 && f < 0.9 && !marker)) {
        const t = (bx.el.innerText || bx.el.getAttribute('src') || bx.el.id || bx.el.tagName).replace(/\s+/g, ' ').trim().slice(0, 24);
        it.cover.push((hidden ? '가려짐: ' : '걸침: ') + t);
      }
    }
    for (const bx of boxes) {
      if (!bx.el.contains(it._el)) continue;
      if (it.x < bx.x - 3 || it.x + it.w > bx.x + bx.w + 3 || it.y < bx.y - 3 || it.y + it.h > bx.y + bx.h + 3) {
        it.cover.push('넘침: 카드 밖으로 ' + (bx.el.id || bx.el.className || bx.el.tagName));
      }
    }
    // 글자 위·아래로 그려진 선(화살표·붓선 등)이 지나가는지: 글자 상자 안 여러 점에서 겹친 요소를 위에서부터 훑음
    // (2026-11-20 사용자: "옮겨감 이런 글씨가 선에 겹쳣어요")
    const LINE = /^(path|line|polyline|polygon|circle|ellipse)$/i;
    let crossed = false;
    const ownBg = getComputedStyle(it._el).backgroundColor;
    const backed = ownBg && !/rgba\(\d+, \d+, \d+, 0(\.[0-4]\d*)?\)|transparent/.test(ownBg);   // 글자 자신에 진한 받침이 있으면 아래 선은 안 보임
    for (const fy of (backed ? [] : [0.3, 0.7])) {
      for (const fx of [0.1, 0.3, 0.5, 0.7, 0.9]) {
        for (const e of document.elementsFromPoint(it.x + it.w * fx, it.y + it.h * fy)) {
          if (e === it._el || e.contains(it._el)) { if (e === it._el || e.tagName === 'SPAN') continue; }
          if (LINE.test(e.tagName)) { if (op(e) > 0.15) { crossed = true; } break; }
          const cs = getComputedStyle(e);
          const opaque = (cs.backgroundColor && !/rgba\(\d+, \d+, \d+, 0\)|transparent/.test(cs.backgroundColor)) || e.tagName === 'IMG' || e.tagName === 'VIDEO';
          if (opaque && !(e.contains(it._el))) break;   // 글자 아래 카드·바탕이 먼저 나오면 그 아래 선은 안 보임
          if (opaque && e.contains(it._el) && e !== document.body && e.id !== 'root') break;   // 글자 받침·카드 위에 쓴 글자
        }
        if (crossed) break;
      }
      if (crossed) break;
    }
    if (crossed) it.cover.push('선: 글자 위나 아래로 선이 지나감');
    it.bottomBox = Math.max(...boxes.filter(bx => bx.el.contains(it._el)).map(bx => bx.y + bx.h), it.y + it.h);
    delete it._el;
  }
  // 카드·그림끼리 겹침: 서로 품지 않는 두 상자가 작은 쪽의 8% 넘게 겹치면 (2026-11-21 사용자: "도형끼리 겹치거나")
  for (let a = 0; a < boxes.length; a++) for (let b = a + 1; b < boxes.length; b++) {
    const A = boxes[a], B = boxes[b];
    if (A.el.contains(B.el) || B.el.contains(A.el)) continue;
    if (A.el.tagName === 'VIDEO' || B.el.tagName === 'VIDEO' || A.el.tagName === 'IMG' && A.w > 1200 || B.el.tagName === 'IMG' && B.w > 1200) continue;   // 바탕 영상·큰 사진 위 카드는 정상
    const ix = Math.max(0, Math.min(A.x + A.w, B.x + B.w) - Math.max(A.x, B.x));
    const iy = Math.max(0, Math.min(A.y + A.h, B.y + B.h) - Math.max(A.y, B.y));
    const small = Math.min(A.w * A.h, B.w * B.h);
    if (small && ix * iy / small >= 0.08 && ix * iy / small < 0.95) {   // 작은 쪽이 큰 쪽 안에 통째로 얹힌 것(형광펜·사진 위 제목 카드)은 일부러 겹친 것
      const nm = (e) => (e.innerText || e.getAttribute('src') || e.id || e.tagName).replace(/\s+/g, ' ').trim().slice(0, 20);
      out.push({text: nm(A.el) + ' ↔ ' + nm(B.el), x: 0, y: 0, w: 1, h: 1, label: false, boxpair: true, cover: [], bottomBox: 0});
    }
  }
  out.push(...boxes.filter(bx => !bx.el.innerText || !bx.el.innerText.trim()).map(bx => ({text: '[' + (bx.el.getAttribute('src') || bx.el.tagName) .split('/').pop().slice(0, 20) + ']',
           x: bx.x, y: bx.y, w: bx.w, h: bx.h, label: false, box: true, cover: [], bottomBox: bx.y + bx.h})));
  return out;
}
"""


def sub_top(ass: Path) -> float:
    """한 줄 자막 상자 위쪽 y (1080 기준)."""
    m = re.search(r"^Style: Sub,[^,]*,(\d+),(?:[^,]*,){12}\d+,([\d.]+),[\d.]+,\d+,\d+,\d+,(\d+)", ass.read_text(encoding="utf-8"), re.M) if ass.exists() else None
    size, outline, mv = (int(m.group(1)), float(m.group(2)), int(m.group(3))) if m else (52, 14, 48)
    return 1080 - mv - outline - size * 1.25


def scan(project: str, only: set[int] | None = None) -> dict:
    from playwright.sync_api import sync_playwright
    pd = _pd(project)
    tl = json.loads((pd / "05_edit" / "hybrid_timeline.json").read_text(encoding="utf-8"))
    top = sub_top(pd / "05_edit" / "subs.ass")
    hb = pd / "04_assets" / "hb"
    res = {"subtitle_top": round(top), "scenes": {}}
    with sync_playwright() as p:
        import os
        exe = "/opt/pw-browsers/chromium"
        try:
            br = p.chromium.launch()
        except Exception:  # noqa: BLE001 — 설치된 브라우저 판이 다르면 미리 깔린 Chromium 으로
            br = p.chromium.launch(executable_path=exe if os.path.isfile(exe) else None)
        pg = br.new_page(viewport={"width": 1920, "height": 1080})
        pg.add_init_script("window.__timelines = window.__timelines || {};")   # 렌더할 때는 HyperFrames 가 만들어 줌
        for x in tl:
            sid = x["scene"]
            if only and sid not in only:
                continue
            f = hb / f"scene_{sid:03d}" / "index.html"
            if not f.exists():
                continue
            pg.goto(f.resolve().as_uri())
            pg.wait_for_timeout(400)
            probs = []
            times = [b0 + bd - 0.05 for b0, bd in x.get("beats", [])] or [x["dur"] - 0.1]
            for t in times:
                allit = pg.evaluate(JS, t)
                for i in allit:
                    if i.get("boxpair") and x.get("type") not in ("outro",):   # 마무리 카드는 사진 액자 위에 제목 카드를 일부러 겹쳐 놓음
                        probs.append({"t": round(t, 1), "kind": "그래픽끼리 겹침", "text": i["text"]})
                labels = [i for i in allit if i["label"] and not i.get("boxpair") and not i.get("box")]
                items = [i for i in allit if not i["label"] and not i.get("boxpair")]
                for L in labels:   # ⑤ 위쪽 출처 줄·장 표시끼리 (2026-11-21: 긴 출처 줄이 장 표시를 덮음 — 예전에는 위쪽 50px 글자를 아예 안 봤음)
                    for M in labels:
                        if L is M or L["x"] > M["x"]:
                            continue
                        ix = max(0, min(L["x"] + L["w"], M["x"] + M["w"]) - max(L["x"], M["x"]))
                        iy = max(0, min(L["y"] + L["h"], M["y"] + M["h"]) - max(L["y"], M["y"]))
                        if ix * iy >= 60:
                            probs.append({"t": round(t, 1), "kind": "글자끼리 겹침", "text": f'{L["text"]} ↔ {M["text"]}'})
                    if L["x"] < -2 or L["x"] + L["w"] > 1922:
                        probs.append({"t": round(t, 1), "kind": "화면 밖 잘림", "text": L["text"]})
                for i in items:   # ② 자막 자리 (글자를 감싼 카드의 아래쪽까지)
                    if i.get("bottomBox", i["y"] + i["h"]) > top + 4:
                        probs.append({"t": round(t, 1), "kind": "자막과 겹침", "text": i["text"], "bottom": round(i.get("bottomBox", i["y"] + i["h"]))})
                    if not i.get("box") and (i["x"] < -2 or i["x"] + i["w"] > 1922 or i["y"] < -2):   # ④ 화면 밖으로 잘림
                        probs.append({"t": round(t, 1), "kind": "화면 밖 잘림", "text": i["text"]})
                    for c in i.get("cover", []):   # ③ 글자 위·아래로 다른 카드·그림이 겹침
                        probs.append({"t": round(t, 1), "kind": "글자와 카드 겹침", "text": f'{i["text"]} ↔ {c}'})
                items = [i for i in items if not i.get("box")]
                for a in range(len(items)):   # ① 글자끼리
                    for b in range(a + 1, len(items)):
                        A, B = items[a], items[b]
                        ix = max(0, min(A["x"] + A["w"], B["x"] + B["w"]) - max(A["x"], B["x"]))
                        iy = max(0, min(A["y"] + A["h"], B["y"] + B["h"]) - max(A["y"], B["y"]))
                        small = min(A["w"] * A["h"], B["w"] * B["h"])
                        if small and (ix * iy / small >= 0.12 or ix * iy >= 300):
                            probs.append({"t": round(t, 1), "kind": "글자끼리 겹침", "text": f'{A["text"]} ↔ {B["text"]}'})
            uniq = []
            for q in probs:
                k = (q["kind"], q["text"])
                if k not in {(u["kind"], u["text"]) for u in uniq}:
                    uniq.append(q)
            if uniq:
                res["scenes"][str(sid)] = {"type": x["type"], "issues": uniq}
        br.close()
    return res


def run(project: str, only: set[int] | None = None) -> dict:
    """hybrid 렌더 끝에서 부름 — 결과를 05_edit/overlap_qa.json 에 쓰고 요약을 출력 (실패해도 렌더는 그대로).
    hybrid 시각표가 없고 캔버스 렌더러 편(<spec>_timeline.json + <spec>_overlay.html)이면 scan_canvas 로 잰다."""
    pd = _pd(project)
    r = scan_canvas(project) if not (pd / "05_edit" / "hybrid_timeline.json").exists() and canvas_spec(pd) else scan(project, only)
    out = _pd(project) / "05_edit" / "overlap_qa.json"
    out.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    n = sum(len(v["issues"]) for v in r["scenes"].values())
    print(f"[overlap] 자막 위쪽 y≈{r['subtitle_top']} · 겹침 {n}건 · 장면 {len(r['scenes'])}개 → {out}")
    for sid, v in r["scenes"].items():
        for q in v["issues"]:
            print(f"  #{sid} {v['type']} {q['t']}s {q['kind']}: {q['text']}")
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--scenes", default="")
    ap.add_argument("--json", default="05_edit/overlap_qa.json")
    a = ap.parse_args()
    only = {int(s) for s in a.scenes.split(",") if s.strip()} or None
    r = scan(a.project, only)
    out = _pd(a.project) / a.json
    out.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    n = sum(len(v["issues"]) for v in r["scenes"].values())
    print(f"[overlap] 자막 위쪽 y≈{r['subtitle_top']} · 겹침 {n}건 · 장면 {len(r['scenes'])}개 → {out}")
    for sid, v in r["scenes"].items():
        for q in v["issues"]:
            print(f"  #{sid} {v['type']} {q['t']}s {q['kind']}: {q['text']}")
    sys.exit(1 if n else 0)


if __name__ == "__main__":
    main()


# ── 캔버스 렌더러 (호기심 지우 삽화 편: 02_script/render_full.py + <spec>_overlay.html) ──────────────
# 2026-11-26 사용자: "해결하시고 검수하고 오늘 업로드하세요" — 포모 편에서 preflight 가 hybrid_timeline.json 만 찾아 멈춤.
# 이 렌더러는 글자를 DOM 이 아니라 캔버스에 그리므로, 같은 overlay 페이지에서 장면을 다시 그리며 fillText 를 가로채
# 글자 상자(위치·크기·글꼴·투명도)를 모아 같은 기준(글자끼리 · 자막 자리 · 화면 밖)으로 잰다.
CANVAS_HOOK = r"""
(() => {
  window.__TXT = [];
  const P = CanvasRenderingContext2D.prototype, F = P.fillText, DI = P.drawImage;
  P.drawImage = function (...a) { try { return DI.apply(this, a) } catch (e) {} };   // 그림 없이 재므로 깨진 그림은 건너뜀
  P.fillText = function (s, X, Y, mw) {
    try {
      const m = this.measureText(s), w = m.width, fs = parseFloat((this.font.match(/(\d+(?:\.\d+)?)px/) || [0, 40])[1]);
      const a = this.textAlign, b = this.textBaseline;
      let x0 = a === 'center' ? X - w / 2 : (a === 'right' || a === 'end') ? X - w : X;
      let y0 = b === 'middle' ? Y - fs * 0.6 : b === 'top' ? Y : Y - fs * 0.9;
      const T = this.getTransform(), pt = (px, py) => [T.a * px + T.c * py + T.e, T.b * px + T.d * py + T.f];
      const [ax, ay] = pt(x0, y0), [bx, by] = pt(x0 + w, y0 + fs * 1.2);
      if (String(s).trim() && this.globalAlpha > 0.15)
        window.__TXT.push({text: String(s), x: Math.min(ax, bx), y: Math.min(ay, by), w: Math.abs(bx - ax), h: Math.abs(by - ay), font: this.font, alpha: this.globalAlpha});
    } catch (e) {}
    return F.call(this, s, X, Y, mw);
  };
})();
"""


def canvas_spec(pd: Path):
    """캔버스 렌더러 편이면 (timeline, spec, overlay) 경로, 아니면 None."""
    for tl in sorted((pd / "05_edit").glob("*_timeline.json")):
        name = tl.name[: -len("_timeline.json")]
        if name == "hybrid":
            continue
        spec, ov = pd / "02_script" / f"{name}.json", pd / "02_script" / f"{name}_overlay.html"
        if spec.exists() and ov.exists():
            return tl, spec, ov
    return None


def scan_canvas(project: str) -> dict:
    """장면마다 화면이 바뀌는 때(낱말 kw 직후)와 끝 무렵을 다시 그려 글자 상자를 잰다. 자막 = 아래 가운데 42px 상자(SUB)."""
    from playwright.sync_api import sync_playwright
    pd = _pd(project)
    tl_p, spec_p, ov_p = canvas_spec(pd)
    tl = json.loads(tl_p.read_text(encoding="utf-8"))
    spec = {s["id"]: s for s in json.loads(spec_p.read_text(encoding="utf-8"))["scenes"]}
    scenes = [{"data": spec[x["id"]], "K": list(x.get("kw", {}).values()), "D": x["dur"], "A": 0, "AD": x["dur"]} for x in tl]
    res = {"renderer": "canvas", "timeline": tl_p.name, "subtitle_top": 966, "scenes": {}}
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": 1920, "height": 1080})
        pg.add_init_script(CANVAS_HOOK)
        pg.goto(ov_p.resolve().as_uri())
        pg.evaluate("(a)=>INIT(a[0],a[1])", [scenes, (pd / "_no_art").resolve().as_uri()])   # 그림 없이도 글자 자리는 같음
        pg.wait_for_function("window.READY===true", timeout=60000)
        for si, x in enumerate(tl):
            times = sorted({round(min(k + 0.7, x["dur"] - 0.05), 2) for k in scenes[si]["K"]} | {round(x["dur"] * 0.5, 2), round(x["dur"] - 0.1, 2)})
            probs = []
            for t in times:
                sub = next((s for a, b, s in x.get("subs", []) if a <= t <= b), "")
                items = pg.evaluate("(a)=>{window.__TXT=[];R(a[0],a[1],a[2]);return window.__TXT}", [si, t, sub])
                subs = [i for i in items if sub and i["text"] == sub and i["y"] > 900]
                rest = [i for i in items if i not in subs]
                sb = subs[0] if subs else None
                for i in rest:
                    if i["x"] < -2 or i["x"] + i["w"] > 1922 or i["y"] < -2 or i["y"] + i["h"] > 1082:
                        probs.append({"t": t, "kind": "화면 밖 잘림", "text": i["text"][:40]})
                    if sb and i["y"] + i["h"] > sb["y"] - 4 and min(i["x"] + i["w"], sb["x"] + sb["w"]) - max(i["x"], sb["x"]) > 0:
                        probs.append({"t": t, "kind": "자막과 겹침", "text": i["text"][:40], "bottom": round(i["y"] + i["h"])})
                for a in range(len(rest)):
                    for b in range(a + 1, len(rest)):
                        A, B = rest[a], rest[b]
                        ix = max(0, min(A["x"] + A["w"], B["x"] + B["w"]) - max(A["x"], B["x"]))
                        iy = max(0, min(A["y"] + A["h"], B["y"] + B["h"]) - max(A["y"], B["y"]))
                        small = min(A["w"] * A["h"], B["w"] * B["h"])
                        if small and (ix * iy / small >= 0.12 or ix * iy >= 300):
                            probs.append({"t": t, "kind": "글자끼리 겹침", "text": f'{A["text"][:30]} ↔ {B["text"][:30]}'})
            uniq = []
            for q in probs:
                if (q["kind"], q["text"]) not in {(u["kind"], u["text"]) for u in uniq}:
                    uniq.append(q)
            if uniq:
                res["scenes"][str(x["id"])] = {"type": x.get("mg", ""), "issues": uniq}
        br.close()
    return res
