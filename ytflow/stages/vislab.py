"""시각 연구소 (vislab) — 필요한 3D·모션그래픽을 레퍼런스로 개발하고, 사용자가 통과시킨 것만 쌓는다 (manual/15-visual-lab.md).

(2026-11-29 사용자: "필요한 상황이 나오면 직접 레퍼런스를 조사하고 작업하고 제가 통과하면 커밋 … 클로드가 1차 필터링을 하고
 제가 최종검수를 해서 커밋을 결정한다 … 잘게 프레임단위를 쪼개서 레퍼런스를 바탕으로 작업 … 만들어진 것들을 정리해서 언제 사용할지 분류")

    python -m ytflow vislab list [--type structure]
    python -m ytflow vislab new <id> --need "…" --type structure [--project P --scene N --subject "광모듈"]
    python -m ytflow vislab frames <id> <영상 파일 | 캡처 폴더> --ref <이름> [--every 1.0] [--scene 0.25]
    python -m ytflow vislab review <id> --ours <우리 렌더 mp4 | 프레임 폴더> [--out review.html]
    python -m ytflow vislab pass <id> [--note "사용자 원문"]
    python -m ytflow vislab reject <id> "사용자 원문"

글(분석·메모)은 styles/lab/<id>/ (Git), 캡처·프레임·검수 페이지는 Drive refs/lab/<id>/ (없으면 .cache/vislab/<id>/).
"""
from __future__ import annotations

import base64
import datetime as dt
import io
import re
import subprocess
from pathlib import Path

import yaml

from .. import config

LAB = config.ROOT / "styles" / "lab"
REG = LAB / "registry.yaml"
SRC = LAB / "sources.yaml"
TYPES = ("structure", "flow", "process", "scale", "change", "mechanism", "place")
STATUS = {"research": "🧪 조사·분해", "build": "🧪 제작", "user-review": "🟡 사용자 검수 대기",
          "approved": "✅ 통과", "rework": "🔧 기각 뒤 다시"}


# ---------------------------------------------------------------- 목록
def _load() -> tuple[str, dict]:
    txt = REG.read_text(encoding="utf-8")
    head = "\n".join(l for l in txt.splitlines() if l.startswith("#")) + "\n\n"
    return head, (yaml.safe_load(txt) or {}).get("items", {}) or {}


def _save(items: dict) -> None:
    head, _ = _load()
    REG.write_text(head + yaml.safe_dump({"items": items}, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")


def items() -> dict:
    return _load()[1]


def store(iid: str) -> Path:
    base = config.DRIVE_DIR / "refs" / "lab" / iid if config.DRIVE_DIR else config.ROOT / ".cache" / "vislab" / iid
    base.mkdir(parents=True, exist_ok=True)
    return base


def listing(typ: str | None = None) -> str:
    L = []
    for k, v in items().items():
        ts = v.get("type") or []
        ts = ts if isinstance(ts, list) else [ts]
        if typ and typ not in ts:
            continue
        L.append(f"{STATUS.get(v.get('status'), v.get('status'))}  {k}  [{', '.join(ts)}]  {v.get('name', '')}")
        if v.get("when"):
            L.append(f"      언제: {v['when']}")
        u = v.get("use") or {}
        if u:
            L.append(f"      쓰기: {', '.join(u.get('scenes') or [])}" + (f" · 세트 {u['set']}" if u.get("set") else "") + (f" · {u['doc']}" if u.get("doc") else ""))
    return "\n".join(L) or "(없음)"


# ---------------------------------------------------------------- 시작
def new(iid: str, need: str, typ: str, project: str = "", scene: str = "", subject: str = "") -> Path:
    if typ not in TYPES:
        raise SystemExit(f"--type 은 {', '.join(TYPES)} 중 하나")
    its = items()
    if iid in its:
        raise SystemExit(f"이미 있음: {iid} ({its[iid].get('status')}) — 이어서 작업하세요")
    d = LAB / iid
    d.mkdir(parents=True, exist_ok=True)
    for f in (LAB / "_template").glob("*.md"):
        (d / f.name).write_text(f.read_text(encoding="utf-8").format(id=iid, type=typ, need=need, project=project or "-", scene=scene or "-"),
                                encoding="utf-8")
    its[iid] = {"name": need, "type": [typ], "status": "research", "use": {}, "when": "", "not_when": "",
                "origin": f"{dt.date.today()} · {project or '-'} 장면 {scene or '-'}", "refs": [], "qa": {}, "history": []}
    _save(its)
    src = (yaml.safe_load(SRC.read_text(encoding="utf-8")) or {}).get("types", {}).get(typ, {})
    q = subject or need
    print(f"[vislab] {iid} 시작 ({typ}: {src.get('name', '')}) → styles/lab/{iid}/ · 캡처는 {store(iid)}")
    print(f"  볼 것: {src.get('look_for', '')}")
    print(f"  출처부터: {', '.join(src.get('sources') or [])}")
    print("  검색어: " + " | ".join(s.replace("{q}", q) for s in src.get("search") or []))
    print("  다음: refs.md 에 레퍼런스를 적고 → 사용자 PC 의 Chrome/ego lite 로 캡처(skills/ref-watch-ego) → vislab frames")
    return d


# ---------------------------------------------------------------- 프레임 분해
IMG = (".png", ".jpg", ".jpeg", ".webp")


def _video_frames(src: Path, out: Path, every: float, scene: float) -> list[tuple[float, Path]]:
    """장면이 바뀌는 순간 + every 초 간격 → out/f_<ms>.jpg"""
    out.mkdir(parents=True, exist_ok=True)
    vf = f"select='gt(scene\\,{scene})+isnan(prev_selected_t)+gte(t-prev_selected_t\\,{every})',showinfo,scale=960:-2"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-i", str(src), "-vf", vf, "-vsync", "vfr", "-q:v", "3",
                        str(out / "_%05d.jpg")], capture_output=True, text=True, encoding="utf-8", errors="replace")
    times = [float(m.group(1)) for m in re.finditer(r"pts_time:([\d.]+)", r.stderr)]
    res = []
    for i, t in enumerate(times, 1):
        f = out / f"_{i:05d}.jpg"
        if f.exists():
            g = out / f"f_{int(t * 1000):07d}.jpg"
            f.replace(g)
            res.append((t, g))
    return res


def _folder_frames(src: Path) -> list[tuple[float, Path]]:
    """ref-watch-ego 캡처 (f_<ms>.png) 등 — 파일 이름의 숫자를 ms 로."""
    res = []
    for f in sorted(p for p in src.iterdir() if p.suffix.lower() in IMG):
        m = re.search(r"(\d+)", f.stem)
        res.append(((int(m.group(1)) / 1000) if m else len(res), f))
    return res


def sheet(frames: list[tuple[float, Path]], out: Path, cols: int = 6, w: int = 320) -> Path:
    from PIL import Image, ImageDraw
    if not frames:
        raise SystemExit("프레임이 없음")
    ims = []
    for t, f in frames:
        im = Image.open(f).convert("RGB")
        im = im.resize((w, int(w * im.height / im.width)))
        ImageDraw.Draw(im).rectangle([0, 0, 74, 20], fill=(0, 0, 0))
        ImageDraw.Draw(im).text((4, 4), f"{t:7.2f}s", fill=(255, 255, 255))
        ims.append(im)
    h = max(i.height for i in ims)
    rows = (len(ims) + cols - 1) // cols
    S = Image.new("RGB", (cols * w, rows * h), (16, 18, 22))
    for k, im in enumerate(ims):
        S.paste(im, ((k % cols) * w, (k // cols) * h))
    S.save(out, quality=88)
    return out


def frames(iid: str, src: str, ref: str, every: float = 1.0, scene: float = 0.25) -> Path:
    if iid not in items():
        raise SystemExit(f"없음: {iid} — vislab new 먼저")
    p = Path(src)
    out = store(iid) / ref
    fr = _folder_frames(p) if p.is_dir() else _video_frames(p, out / "frames", every, scene)
    sh = sheet(fr, out / "sheet.jpg")
    bd = LAB / iid / "breakdown.md"
    L = ["", f"## {ref}", f"원본: `{p.name}` · 프레임 {len(fr)}장 · 접촉 인화 `{sh}`", "",
         "| 시각 | 프레임 | 대사가 하는 일 | 화면(주체) | 카메라 | 변화(동사) | 글자 | 빛·색·재질 | 가져올 것 / 안 가져올 것 |",
         "|---|---|---|---|---|---|---|---|---|"]
    L += [f"| {t:.2f} | {f.name} | | | | | | | |" for t, f in fr]
    with bd.open("a", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")
    its = items()
    refs = its[iid].setdefault("refs", [])
    if not any(r.get("name") == ref for r in refs):
        refs.append({"name": ref, "source": p.name, "frames": len(fr), "store": str(out)})
    _save(its)
    print(f"[vislab] {iid} · {ref}: 프레임 {len(fr)}장 → {sh}\n  분해표 줄 추가 → styles/lab/{iid}/breakdown.md (칸을 채우세요, manual/15 §3)")
    return sh


# ---------------------------------------------------------------- 검수 페이지
def _b64(f: Path, w: int = 1100) -> str:
    from PIL import Image
    im = Image.open(f).convert("RGB")
    if im.width > w:
        im = im.resize((w, int(w * im.height / im.width)))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=78)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def _md_table(md: str) -> str:
    import html
    rows = [l for l in md.splitlines() if l.startswith("|") and not re.match(r"^\|[-| ]+\|$", l)]
    if not rows:
        return ""
    cells = [[html.escape(c.strip()) for c in r.strip("|").split("|")] for r in rows]
    th = "".join(f"<th>{c}</th>" for c in cells[0])
    tb = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in cells[1:])
    return f"<table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table>"


def review(iid: str, ours: str, out: str | None = None, n: int = 12) -> Path:
    import html
    it = items().get(iid)
    if not it:
        raise SystemExit(f"없음: {iid}")
    st = store(iid)
    p = Path(ours)
    if p.is_dir():
        fr = _folder_frames(p)
    else:
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                   capture_output=True, text=True).stdout.strip() or 0)
        od = st / "_ours"
        od.mkdir(exist_ok=True)
        fr = []
        for k in range(n):
            t = dur * (k + 0.5) / n
            f = od / f"o_{int(t * 1000):07d}.jpg"
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", str(p), "-frames:v", "1", "-vf", "scale=960:-2", str(f)])
            if f.exists():
                fr.append((t, f))
    ours_sheet = sheet(fr, st / "ours_sheet.jpg", cols=4, w=480)
    d = LAB / iid
    brief = (d / "brief.md").read_text(encoding="utf-8") if (d / "brief.md").exists() else ""
    qa = (d / "qa.md").read_text(encoding="utf-8") if (d / "qa.md").exists() else ""
    need = re.search(r"\*\*시청자가 이해해야 할 것 \(한 문장\):\*\*\s*(.+)", brief)
    refs = "".join(f'<figure><figcaption>레퍼런스 · {html.escape(r["name"])} <small>{html.escape(r.get("source", ""))}</small></figcaption>'
                   f'<img src="{_b64(Path(r["store"]) / "sheet.jpg")}" alt="{html.escape(r["name"])} 프레임"></figure>'
                   for r in it.get("refs") or [] if (Path(r.get("store", "")) / "sheet.jpg").exists())
    page = f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>시각 검수 {html.escape(iid)}</title>
<style>
:root{{--bg:#f6f6f3;--fg:#17191d;--muted:#5f6670;--line:#d9dbd6;--ok:#1f7a45;--card:#fff}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#121417;--fg:#e8eaed;--muted:#9aa1ab;--line:#2c3036;--ok:#5fd394;--card:#1a1d22}}}}
:root[data-theme="dark"]{{--bg:#121417;--fg:#e8eaed;--muted:#9aa1ab;--line:#2c3036;--ok:#5fd394;--card:#1a1d22}}
body{{margin:0;background:var(--bg);color:var(--fg);font:15px/1.6 system-ui,"Apple SD Gothic Neo","Malgun Gothic",sans-serif}}
main{{max-width:1180px;margin:0 auto;padding:20px 16px 48px}}
h1{{font-size:22px;margin:0 0 4px}} h2{{font-size:16px;margin:28px 0 10px}} .muted{{color:var(--muted)}}
.need{{font-size:18px;border-left:3px solid var(--fg);padding:6px 12px;background:var(--card)}}
figure{{margin:0 0 16px}} figcaption{{font-weight:600;margin-bottom:6px}} figcaption small{{color:var(--muted);font-weight:400}}
img{{width:100%;height:auto;border-radius:6px;border:1px solid var(--line)}}
.wrap{{overflow-x:auto}} table{{border-collapse:collapse;width:100%;font-size:13.5px;background:var(--card)}}
th,td{{border:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}}
.ask{{margin-top:28px;padding:12px 14px;border:1px solid var(--line);border-radius:6px;background:var(--card)}}
</style></head><body><main>
<h1>시각 검수 · {html.escape(it.get('name', iid))}</h1>
<p class="muted">{html.escape(iid)} · {html.escape(', '.join(it.get('type') or []))} · 상태 {html.escape(STATUS.get(it.get('status'), str(it.get('status'))))} · Claude 1차 검수를 통과한 판입니다 (manual/15 §4)</p>
<p class="need">{html.escape(need.group(1).strip() if need else it.get('name', ''))}</p>
<h2>우리 판 (시간 순)</h2><figure><img src="{_b64(ours_sheet, 1600)}" alt="우리 판 프레임"></figure>
<h2>레퍼런스 (프레임 분해)</h2>{refs or '<p class="muted">레퍼런스 캡처 없음</p>'}
<h2>Claude 1차 검수</h2><div class="wrap">{_md_table(qa)}</div>
<h2>고른 방향</h2><div class="wrap">{_md_table(brief.split('## 고른 방향', 1)[-1]) if '## 고른 방향' in brief else ''}</div>
<div class="ask">통과 / 기각을 알려 주세요. 통과하면 main 에 넣고 '언제 쓰나' 목록에 올립니다. 기각이면 이유를 기준으로 바꿔 다시 만듭니다.</div>
</main></body></html>"""
    o = Path(out) if out else st / "review.html"
    o.write_text(page, encoding="utf-8")
    its = items()
    if its[iid].get("status") in ("research", "build", "rework"):
        its[iid]["status"] = "user-review"
        _save(its)
    print(f"[vislab] 검수 페이지 → {o} ({o.stat().st_size // 1024} KB) — Artifact 로 올려 사용자에게 보이세요")
    return o


# ---------------------------------------------------------------- 판정
def verdict(iid: str, ok: bool, note: str = "") -> None:
    its = items()
    if iid not in its:
        raise SystemExit(f"없음: {iid}")
    its[iid]["status"] = "approved" if ok else "rework"
    its[iid].setdefault("history", []).append({"date": str(dt.date.today()), "verdict": "pass" if ok else "reject", "note": note})
    _save(its)
    if note:
        from . import manualgraph
        manualgraph.add_feedback(note, "review", "", "", f"vislab {iid} {'통과' if ok else '기각'} (manual/15 §5)", False, "trial", "main")
    if ok:
        print(f"[vislab] ✅ {iid} 통과 — 할 일: ① registry 의 use·when·not_when 확인 ② manual/usage.yaml·장면 문서·manual/15 §6 표 "
              f"③ lab/{iid} 브랜치를 main 에 합치기")
    else:
        print(f"[vislab] 🔧 {iid} 기각 — 이유를 §4 기준 말로 바꿔 고친 뒤 다시 review (취향이면 이 템플릿 메모에만)")


def main(argv: list[str] | None = None) -> int:
    import argparse
    ap = argparse.ArgumentParser(prog="ytflow vislab", description="시각 연구소 — 레퍼런스로 3D·모션그래픽 개발 (manual/15)")
    sub = ap.add_subparsers(dest="cmd")
    ls = sub.add_parser("list"); ls.add_argument("--type")
    nw = sub.add_parser("new"); nw.add_argument("id"); nw.add_argument("--need", required=True); nw.add_argument("--type", required=True)
    nw.add_argument("--project", default=""); nw.add_argument("--scene", default=""); nw.add_argument("--subject", default="")
    fr = sub.add_parser("frames"); fr.add_argument("id"); fr.add_argument("src"); fr.add_argument("--ref", required=True)
    fr.add_argument("--every", type=float, default=1.0); fr.add_argument("--scene", type=float, default=0.25)
    rv = sub.add_parser("review"); rv.add_argument("id"); rv.add_argument("--ours", required=True); rv.add_argument("--out")
    ps = sub.add_parser("pass"); ps.add_argument("id"); ps.add_argument("--note", default="")
    rj = sub.add_parser("reject"); rj.add_argument("id"); rj.add_argument("note")
    a = ap.parse_args(argv)
    if a.cmd == "new":
        new(a.id, a.need, a.type, a.project, a.scene, a.subject)
    elif a.cmd == "frames":
        frames(a.id, a.src, a.ref, a.every, a.scene)
    elif a.cmd == "review":
        review(a.id, a.ours, a.out)
    elif a.cmd == "pass":
        verdict(a.id, True, a.note)
    elif a.cmd == "reject":
        verdict(a.id, False, a.note)
    else:
        print(listing(getattr(a, "type", None)))
    return 0
