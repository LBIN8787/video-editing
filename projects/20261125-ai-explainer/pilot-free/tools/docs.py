"""원문 캡처 + 강조할 문장 위치 기록. python docs.py"""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

OUT = Path(__file__).parent / "img"
A = "https://www.anthropic.com/institute/recursive-self-improvement"
R = "https://www.rand.org/pubs/perspectives/PEA5068-1.html"
JOBS = [("doc_anth_title", A, None), ("doc_anth_rubric", A, "chose the problem"),
        ("doc_rand_title", R, None), ("doc_rand_agenda", R, "research agenda")]
JS = """(find) => {
  if (!find) { const el = document.querySelector('h1'); if (!el) return {err:'no h1'};
    if (window.__s !== 1) { el.scrollIntoView({block:'center'}); window.__s = 1; }
    const q = el.getBoundingClientRect(); return {text: el.innerText, rects: [[q.x,q.y,q.width,q.height]]}; }
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n; while ((n = w.nextNode())) { if (n.textContent.includes(find)) break; }
  if (!n) return {err:'not found'};
  const t = n.textContent, i = t.indexOf(find);
  let s = t.lastIndexOf('.', i) + 1, e = t.indexOf('.', i); e = e < 0 ? t.length : e + 1;
  while (t[s] === ' ' || t[s] === '\\n') s++;
  const rg = document.createRange(); rg.setStart(n, s); rg.setEnd(n, e);
  if (window.__s !== 1) { n.parentElement.scrollIntoView({block:'center'}); window.__s = 1; }
  return {text: t.slice(s, e), rects: [...rg.getClientRects()].map(q => [q.x,q.y,q.width,q.height])};
}"""
res = {}
with sync_playwright() as pw:
    b = pw.chromium.launch()
    ctx = b.new_context(viewport={"width": 1600, "height": 900}, device_scale_factor=1.2)
    for id_, url, find in JOBS:
        p = ctx.new_page()
        try:
            p.goto(url, wait_until="domcontentloaded", timeout=60000)
            p.wait_for_timeout(3500)
            p.add_style_tag(content="[id*=cookie],[class*=cookie],[class*=Cookie],[id*=onetrust],[class*=consent]{display:none!important}")
            r = p.evaluate(JS, find)
            p.wait_for_timeout(800)
            if "err" not in r:
                r = p.evaluate(JS, find)
            p.screenshot(path=str(OUT / f"{id_}.png"))
            res[id_] = {"url": url, "scale": 1.2, **r}
            print(id_, json.dumps(r, ensure_ascii=False)[:220])
        except Exception as e:
            print(id_, "ERR", e); res[id_] = {"err": str(e)}
        p.close()
    b.close()
(OUT / "docs.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
