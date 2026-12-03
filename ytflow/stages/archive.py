"""공공 기록 영상·사진 (역사·교양 주제의 '자료 화면').

클라우드에서 막히지 않고, 저작권 걱정이 없는 곳만 씁니다.
- 미국 의회도서관(LoC) loc.gov JSON API: 사진(photos)·영화(film-and-videos).
  1930년 이전 발행물은 미국에서 퍼블릭 도메인. 사진은 대부분 'No known restrictions'.
  항목마다 rights 를 저장하고, 'copyright' 표기가 있으면 쓰지 않습니다.
- NASA images-api (퍼블릭 도메인) — media.py/clips 쪽에서 사용.
- 위키미디어 공용(Commons) API: 주제에 맞는 사진 (v15 — 장 표지가 늘 NASA 사진이 되지 않게).
  라이선스는 퍼블릭 도메인·CC0·CC BY·CC BY-SA (NC·ND 는 거름, BY-SA 허용은 2026-12-03 사용자). 출처 표기(credit)를 함께 저장.
- 스미스소니언 Open Access API (2026-11-15): 박물관 소장품 사진. 이미지마다 usage.access 가 'CC0' 인 것만.
  키: 환경변수 SI_API_KEY (api.data.gov 무료 키). 없으면 DEMO_KEY (시간당 30회 정도 — 가끔 쓰기엔 충분).

사진은 still_to_clip() 으로 16:9 무음 영상(세로 사진은 흐린 배경 채움)으로 바꿔
hybrid.json 의 footage 에 넣습니다. 하이브리드 렌더러가 천천히 다가가는 움직임을 더합니다.

    python -m ytflow archive search "influenza 1918" [--films]
    python -m ytflow archive commons "exam classroom"
    python -m ytflow archive si "steam locomotive"
"""
from __future__ import annotations

import json
import subprocess
import time
import urllib.parse
import urllib.request
from pathlib import Path

UA = {"User-Agent": "ytflow (research; contact via repo)"}


def _get(url: str, timeout: int = 40) -> bytes:
    for k in range(4):  # LoC 는 빠르게 여러 번 부르면 429
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout).read()
        except Exception as e:  # noqa: BLE001
            if k == 3:
                raise
            time.sleep(10 * (k + 1))   # LoC·위키미디어 429 대비
    return b""


def loc_search(term: str, films: bool = False, n: int = 12) -> list[dict]:
    kind = "film-and-videos" if films else "photos"
    d = json.loads(_get(f"https://www.loc.gov/{kind}/?q={urllib.parse.quote(term)}&fo=json&c={n}"))
    out = []
    for r in d.get("results", [])[:n]:
        im = r.get("image_url") or []
        out.append({"title": r.get("title", ""), "date": r.get("date", ""), "item": r.get("id"),
                    "image": im[-1].split("#")[0] if im else ""})
    return out


def loc_item(item_url: str) -> dict:
    """항목의 권리 표기와 내려받을 파일(가장 큰 jpg 또는 mp4)."""
    d = json.loads(_get(item_url.replace("http://", "https://").rstrip("/") + "/?fo=json"))
    it = d.get("item", {})
    rights = it.get("rights_advisory") or it.get("rights") or ""
    rights = " ".join(rights) if isinstance(rights, list) else str(rights)
    files = [x for r in d.get("resources", []) for f in r.get("files", []) for x in f]
    mp4 = [x for x in files if (x.get("url") or "").endswith(".mp4")]
    jpg = sorted([x for x in files if (x.get("url") or "").endswith(".jpg")], key=lambda x: x.get("width") or 0)
    best = (mp4 or jpg[-1:] or [{}])[0] if mp4 else (jpg[-1] if jpg else {})
    return {"title": it.get("title"), "date": it.get("date"), "rights": rights[:400], "url": best.get("url"),
            "usable": "copyright" not in rights.lower() or "no known" in rights.lower() or "not aware of any" in rights.lower()}


def download(url: str, out: Path) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(_get(url, timeout=300))
    return out


def still_to_clip(img: Path, out: Path, dur: float = 30.0, tone: str = "") -> Path:
    """사진 → 1920x1080 무음 영상. 가로 사진은 꽉 채우고, 세로 사진은 흐린 배경 위에 가운데."""
    from PIL import Image
    w, h = Image.open(img).size
    if w / h >= 1.25:
        vf = "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080"
    else:
        vf = ("split[a][b];[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30:3,eq=brightness=-0.08[bg];"
              "[b]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0")
    if tone:
        vf += "," + tone
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-loop", "1", "-i", str(img), "-t", f"{dur:.1f}",
                    "-filter_complex", vf + ",format=yuv420p", "-r", "30", "-c:v", "libx264", "-crf", "18", "-tune", "stillimage",
                    str(out)], check=True)
    return out


OK_LICENSE = ("public domain", "cc0", "cc by 1.0", "cc by 2.0", "cc by 2.5", "cc by 3.0", "cc by 4.0", "cc by-sa", "no restrictions", "pdm")


def license_ok(name: str) -> bool:
    n = (name or "").lower().strip()
    if any(x in n for x in ("nc", "nd", "noncommercial", "noderiv")):
        return False
    return any(n.startswith(x) for x in OK_LICENSE)


def commons_search(term: str, n: int = 12, width: int = 1920) -> list[dict]:
    """위키미디어 공용 사진 검색 → 허용 라이선스만. [{title, license, artist, url, page, credit}]"""
    q = urllib.parse.urlencode({"action": "query", "generator": "search", "gsrsearch": f"filetype:bitmap {term}", "gsrnamespace": 6,
                                "gsrlimit": n * 2, "prop": "imageinfo", "iiprop": "url|extmetadata|size", "iiurlwidth": width, "format": "json"})
    d = json.loads(_get("https://commons.wikimedia.org/w/api.php?" + q))
    out = []
    for p in (d.get("query") or {}).get("pages", {}).values():
        ii = (p.get("imageinfo") or [{}])[0]
        m = ii.get("extmetadata") or {}
        lic = (m.get("LicenseShortName") or {}).get("value", "")
        if not license_ok(lic) or ii.get("width", 0) < 1200:
            continue
        import re as _re
        artist = _re.sub(r"<[^>]+>", "", (m.get("Artist") or {}).get("value", "")).strip()[:60]
        if artist.lower().startswith("no machine-readable") or artist.lower().startswith("unknown"):
            artist = ""
        title = p["title"].removeprefix("File:")
        out.append({"title": title, "license": lic, "artist": artist, "url": ii.get("thumburl") or ii.get("url"),
                    "page": ii.get("descriptionurl", ""), "credit": f"{lic} · {artist or '작자 미상'} · 위키미디어 공용 · {title.rsplit('.', 1)[0][:50]}"})
    return out[:n]


def commons_file(title: str, width: int = 1920) -> dict | None:
    """파일 이름 하나로 라이선스·작자·주소 (검색보다 가벼움). 허용 라이선스가 아니면 None."""
    q = urllib.parse.urlencode({"action": "query", "titles": "File:" + title, "prop": "imageinfo",
                                "iiprop": "url|extmetadata", "iiurlwidth": width, "format": "json"})
    d = json.loads(_get("https://commons.wikimedia.org/w/api.php?" + q))
    for p in (d.get("query") or {}).get("pages", {}).values():
        ii = (p.get("imageinfo") or [{}])[0]
        m = ii.get("extmetadata") or {}
        lic = (m.get("LicenseShortName") or {}).get("value", "")
        if not license_ok(lic):
            return None
        import re as _re
        artist = _re.sub(r"<[^>]+>", "", (m.get("Artist") or {}).get("value", "")).strip()[:60]
        if artist.lower().startswith(("no machine-readable", "unknown")):
            artist = ""
        return {"title": title, "license": lic, "artist": artist, "url": ii.get("thumburl") or ii.get("url"), "page": ii.get("descriptionurl", ""),
                "credit": f"{lic} · {artist or '작자 미상'} · 위키미디어 공용 · {title.rsplit('.', 1)[0][:50]}"}
    return None


def si_search(term: str, n: int = 12) -> list[dict]:
    """스미스소니언 Open Access — CC0 이미지만. [{title, license, url, page, unit, credit}]"""
    import os
    key = os.environ.get("SI_API_KEY") or "DEMO_KEY"
    q = urllib.parse.urlencode({"q": f"{term} AND online_media_type:Images", "rows": min(100, n * 4), "api_key": key})
    d = json.loads(_get("https://api.si.edu/openaccess/api/v1.0/search?" + q))
    out = []
    for x in (d.get("response") or {}).get("rows", []):
        dn = (x.get("content") or {}).get("descriptiveNonRepeating") or {}
        for m in (dn.get("online_media") or {}).get("media", []):
            if m.get("type") != "Images" or (m.get("usage") or {}).get("access") != "CC0":
                continue
            res = {r.get("label", ""): r.get("url", "") for r in m.get("resources", [])}
            url = res.get("High-resolution JPEG") or res.get("Screen Image") or m.get("content", "")
            if not url:
                continue
            import re as _re
            title = _re.sub(r"<[^>]+>", "", x.get("title") or "").strip()[:80]
            unit = dn.get("data_source") or dn.get("unit_code", "")
            out.append({"title": title, "license": "CC0", "url": url, "page": dn.get("record_link", ""), "unit": unit,
                        "size": f"{m.get('width', '')}x{m.get('height', '')}",
                        "credit": f"CC0 · {unit} · 스미스소니언 Open Access · {title[:50]}"})
            break   # 한 소장품에 사진 한 장
        if len(out) >= n:
            break
    return out


def main(argv: list[str]) -> None:
    if argv and argv[0] == "si":
        for t in argv[1:]:
            print("#", t)
            for r in si_search(t):
                print(f"  CC0 | {r['size']:10s} | {r['title'][:60]} | {r['unit'][:30]} | {r['url']}")
        return
    if argv and argv[0] == "commons":
        for k, t in enumerate(argv[1:]):
            if k:
                time.sleep(6)   # 연달아 부르면 429
            print("#", t)
            for r in commons_search(t):
                print(f"  {r['license']:14s} | {r['title'][:70]} | {r['page']}")
        return
    if not argv or argv[0] != "search":
        print(__doc__)
        return
    films = "--films" in argv
    for t in [a for a in argv[1:] if not a.startswith("--")]:
        print("#", t)
        for r in loc_search(t, films):
            print(f"  {r['date'][:10]:10s} | {r['title'][:80]} | {r['item']} | {r['image']}")
