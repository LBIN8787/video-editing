# 원문 페이지 본문 텍스트를 받아 인용할 문장 찾기 (읽기만)
import sys, pathlib
from playwright.sync_api import sync_playwright
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
URLS = {"tenable": "https://www.tenable.com/blog/anthropics-lattice-cryptography-papers-what-they-mean-for-post-quantum-security",
        "bd": "https://breakingdefense.com/2026/12/nsa-urges-immediate-shift-to-post-quantum-encryption-for-national-security-systems/",
        "do": "https://www.defenseone.com/threats/2026/12/anthropic-research-raises-questions-about-security-post-quantum-encryption/417494/",
        "qcr": "https://quantumcomputingreport.com/anthropic-publishes-ai-discovered-quasi-polynomial-quantum-algorithm-for-structured-lattices/"}
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 1920, "height": 1080})
    for k, u in URLS.items():
        try:
            pg.goto(u, wait_until="domcontentloaded", timeout=60000); pg.wait_for_timeout(5000)
            (OUT / f"{k}.txt").write_text(pg.inner_text("body"), encoding="utf-8"); print(k, "ok", len(pg.inner_text("body")))
        except Exception as e: print(k, "fail", e)
    b.close()
