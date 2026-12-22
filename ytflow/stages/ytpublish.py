"""유튜브 올리기·관리 (공식 YouTube Data API v3, docs/24-youtube-publish.md).

05_edit/youtube.md(yt-pack)의 제목·설명란·태그 + channel.yaml 의 youtube 설정으로
  업로드(예약 공개) → 썸네일 → 자막(한국어) → 재생목록 → 결과 기록(05_edit/youtube_publish.json)
까지 한 번에 한다. 표준 라이브러리 + Pillow 만 쓴다 (GitHub Actions 에서도 그대로 돈다).

인증 (키를 채팅에 쓰지 않음): 환경변수 YT_CLIENT_ID · YT_CLIENT_SECRET · YT_REFRESH_TOKEN
  채널마다 토큰이 따로 (channel.yaml youtube.credentials: KNOWLEDGE → YT_*_KNOWLEDGE, 또는 PC 의 youtube_knowledge.json)
  - 한 번만: 사용자 PC 에서 python scripts/youtube_auth.py client_secret.json --to-github
    (이미 로그인된 브라우저에서 '허용' → 토큰이 GitHub 저장소 비밀값으로 바로 들어감)
  - 실제 올리기는 GitHub Actions(.github/workflows/youtube-publish.yml)가 한다:
    클라우드·PC 어디서든 python -m ytflow yt-publish <프로젝트> --via github

API 로 못 하는 것 (Studio 에서 직접): 썸네일 '테스트 및 비교'(A/B/C), 댓글 고정, 수익 창출 설정, 최종 화면·카드.
"""
from __future__ import annotations

import datetime as dt
import io
import json
import os
import re
import urllib.parse
import urllib.request
from pathlib import Path

from .. import config
from ..project import Project

API = "https://www.googleapis.com/youtube/v3"
UP = "https://www.googleapis.com/upload/youtube/v3"
KST = dt.timezone(dt.timedelta(hours=9))
DEFAULTS = {
    "category_id": "25",            # 25 뉴스/정치 (시장 브리핑), 27 교육, 22 인물/블로그
    "default_language": "ko",
    "made_for_kids": False,
    "license": "youtube",
    "embeddable": True,
    "public_stats": True,
    "notify_subscribers": True,
    "publish_time": "10:00",        # 한국 시간. 이미 지났으면 바로 공개
    "privacy": "private",           # 예약 시간이 지났을 때의 공개 상태 (public | unlisted | private)
    "playlists": {},                 # 종류 → 재생목록 이름 (없으면 만든다)
    "captions": True,
    "synthetic_media": False,       # '변경되거나 합성된 콘텐츠' — 실제처럼 보이는 합성이 있으면 true
}


# ---------------------------------------------------------------- 설정·문구
def settings(pr: Project) -> dict:
    import yaml
    s = dict(DEFAULTS)
    try:
        ed = yaml.safe_load((pr.path / "edit.yaml").read_text(encoding="utf-8")) or {}
        cy = config.ROOT / "channels" / str(ed.get("channel")) / "channel.yaml"
        if cy.exists():
            s.update((yaml.safe_load(cy.read_text(encoding="utf-8")) or {}).get("youtube") or {})
    except Exception:  # noqa: BLE001
        pass
    return s


def pack(pr: Project) -> dict:
    """05_edit/youtube.md → 제목(1번)·설명란·태그."""
    md = (pr.dir("edit") / "youtube.md").read_text(encoding="utf-8")
    title = re.search(r"## 제목[^\n]*\n1\. (.+)", md).group(1).strip()
    desc = re.search(r"## 설명란[^\n]*\n```\n(.*?)\n```", md, re.S).group(1).strip()
    tm = re.search(r"## 태그\n(.+)", md)
    tags = [t.strip() for t in tm.group(1).split(",")] if tm else []
    return {"title": title[:100], "description": desc[:5000], "tags": tags}


def kind_of(pr: Project) -> str:
    n = pr.path.name
    return "weekly" if n.endswith(("-weekly", "-review")) else "analysis" if n.endswith("-analysis") else \
        "tech" if "-tech" in n else "biz" if "-biz" in n else "deep" if "deep" in n or "call" in n else "briefing"


def publish_at(s: dict, at: str | None, now: dt.datetime | None = None) -> str | None:
    """예약 시각(UTC ISO) — at 이 있으면 그것, 없으면 오늘 publish_time(KST). 이미 지났으면 None(바로 공개)."""
    now = now or dt.datetime.now(dt.timezone.utc)
    if str(at).lower() == "none":   # 예약 없이 올림 (2026-11-29 사용자: 끝나면 바로 비공개로 올리고, 본 뒤 예약으로 바꿈)
        return None
    if at:
        t = dt.datetime.fromisoformat(at)
        t = t if t.tzinfo else t.replace(tzinfo=KST)
    else:
        if s.get("publish_time") in (None, "", "none", False):   # 예약 없이 바로 (privacy 그대로 — 일부 공개 검토용 채널 등)
            return None
        h, m = map(int, str(s.get("publish_time", "10:00")).split(":"))
        t = now.astimezone(KST).replace(hour=h, minute=m, second=0, microsecond=0)
    if t <= now + dt.timedelta(minutes=5):
        return None
    return t.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")


def ass_to_srt(ass: Path) -> str:
    def t(x):
        h, m, s = x.split(":")
        sec = int(h) * 3600 + int(m) * 60 + float(s)
        return f"{int(sec // 3600):02d}:{int(sec % 3600 // 60):02d}:{int(sec % 60):02d},{int(round(sec % 1 * 1000)) % 1000:03d}"
    out, k = [], 0
    for ln in ass.read_text(encoding="utf-8").splitlines():
        if ln.startswith("Dialogue:"):
            f = ln.split(",", 9)
            k += 1
            out.append(f"{k}\n{t(f[1])} --> {t(f[2])}\n{re.sub(r'{[^}]*}', '', f[9]).replace(chr(92) + 'N', chr(10))}\n")
    return "\n".join(out)


# ---------------------------------------------------------------- API
KEYS = ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")


def secrets_dir() -> Path:
    """PC 에 둔 유튜브 권한 파일 위치 (커밋 안 됨). 환경변수 YTFLOW_SECRETS, 없으면 ~/.ytflow."""
    return Path(os.environ.get("YTFLOW_SECRETS") or Path.home() / ".ytflow")


def creds(name: str | None = None) -> dict:
    """채널별 권한: 채널마다 브랜드 계정이 달라 토큰도 따로다 (channel.yaml youtube.credentials, 예: KNOWLEDGE).
    찾는 순서 — 환경변수 YT_*_<이름> → (이름 없을 때) YT_* → PC 파일 <YTFLOW_SECRETS>/youtube_<이름|default>.json"""
    sfx = f"_{name.upper()}" if name else ""
    got = {k: os.environ.get(k + sfx) for k in KEYS}
    if not all(got.values()) and not name:
        got = {k: os.environ.get(k) for k in KEYS}
    if not all(got.values()):
        f = secrets_dir() / f"youtube_{(name or 'default').lower()}.json"
        if f.exists():
            got = json.loads(f.read_text(encoding="utf-8"))
    miss = [k + sfx for k in KEYS if not got.get(k)]
    if miss:
        raise SystemExit(f"[yt-publish] 인증 정보 없음: {', '.join(miss)} — 한 번만: python scripts/youtube_auth.py"
                         + (f" --name {name}" if name else "") + " (docs/24-youtube-publish.md §1)")
    return got


def _token(name: str | None = None) -> str:
    c = creds(name)
    body = urllib.parse.urlencode({"client_id": c["YT_CLIENT_ID"], "client_secret": c["YT_CLIENT_SECRET"],
                                   "refresh_token": c["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"}).encode()
    with urllib.request.urlopen(urllib.request.Request("https://oauth2.googleapis.com/token", data=body), timeout=60) as r:
        return json.loads(r.read())["access_token"]


def _req(tok, method, url, body=None, ctype="application/json", headers=None):
    h = {"Authorization": f"Bearer {tok}", **(headers or {})}
    if body is not None:
        h["Content-Type"] = ctype
        if isinstance(body, (dict, list)):
            body = json.dumps(body, ensure_ascii=False).encode()
    import time
    for k in range(4):   # 409 ABORTED·5xx 는 유튜브 쪽 일시 오류 → 잠시 뒤 다시 (2026-11-13 재생목록 409 발생)
        req = urllib.request.Request(url, data=body, method=method, headers=h)
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                raw = r.read()
                return (json.loads(raw) if raw else {}), r.headers
        except urllib.error.HTTPError as e:
            msg = e.read()[:600].decode("utf-8", "replace")
            if e.code in (409, 500, 502, 503, 504) and k < 3 and "upload/youtube/v3/videos" not in url:
                time.sleep(3 * 2 ** k)
                continue
            raise SystemExit(f"[yt-publish] {method} {url.split('?')[0]} → {e.code}: {msg}")


def upload(tok, video: Path, meta: dict) -> str:
    url = f"{UP}/videos?uploadType=resumable&part=snippet,status"
    _, h = _req(tok, "POST", url, meta, headers={"X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(video.stat().st_size)})
    loc = h["Location"]
    data, _ = _req(tok, "PUT", loc, video.read_bytes(), ctype="video/mp4")
    return data["id"]


def thumbnail(tok, vid: str, png: Path) -> None:
    from PIL import Image
    im = Image.open(png).convert("RGB")
    q, buf = 92, io.BytesIO()
    while True:   # 유튜브 썸네일 한도 2MB
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=q)
        if buf.tell() < 2 * 1024 * 1024 or q <= 60:
            break
        q -= 8
    _req(tok, "POST", f"{UP}/thumbnails/set?videoId={vid}&uploadType=media", buf.getvalue(), ctype="image/jpeg")


def captions(tok, vid: str, srt: str, name: str = "한국어") -> None:
    b = "ytflowboundary"
    meta = json.dumps({"snippet": {"videoId": vid, "language": "ko", "name": name, "isDraft": False}}, ensure_ascii=False)
    body = (f"--{b}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{meta}\r\n"
            f"--{b}\r\nContent-Type: application/octet-stream\r\n\r\n{srt}\r\n--{b}--").encode()
    _req(tok, "POST", f"{UP}/captions?part=snippet&uploadType=multipart", body, ctype=f"multipart/related; boundary={b}")


def playlist(tok, vid: str, title: str) -> str:
    data, _ = _req(tok, "GET", f"{API}/playlists?part=snippet&mine=true&maxResults=50")
    pid = next((p["id"] for p in data.get("items", []) if p["snippet"]["title"] == title), None)
    if not pid:
        made, _ = _req(tok, "POST", f"{API}/playlists?part=snippet,status",
                       {"snippet": {"title": title, "defaultLanguage": "ko"}, "status": {"privacyStatus": "public"}})
        pid = made["id"]
    _req(tok, "POST", f"{API}/playlistItems?part=snippet", {"snippet": {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": vid}}})
    return pid


# ---------------------------------------------------------------- 실행
def slot_at(pr: Project, s: dict) -> str | None:
    """같은 날 같은 채널에서 이미 올린 영상 수 n → n 번째 공개 시각 (2026-11-17 사용자: "하루에 세개까지 올려도 됩니다, 제한을 두지는 않는다").
    channel.yaml youtube.publish_slots (예: ["10:00", "12:00", "18:00"]), 칸을 넘으면 마지막 칸 뒤로 2시간씩. 첫 영상은 None(기존 publish_time)."""
    import re as _re
    day = pr.path.name[:8]
    slots = [str(x) for x in (s.get("publish_slots") or [])]
    if not (day.isdigit() and slots):
        return None
    ch = _re.search(r"^channel:\s*(\S+)", (pr.path / "edit.yaml").read_text(encoding="utf-8"), _re.M) if (pr.path / "edit.yaml").exists() else None
    n = 0
    for q in sorted(pr.path.parent.glob(f"{day}-*")):
        if q == pr.path or not (q / "05_edit" / "youtube_publish.json").exists():
            continue
        try:
            if not json.loads((q / "05_edit" / "youtube_publish.json").read_text(encoding="utf-8")).get("video_id"):
                continue
        except ValueError:
            continue
        qc = _re.search(r"^channel:\s*(\S+)", (q / "edit.yaml").read_text(encoding="utf-8"), _re.M) if (q / "edit.yaml").exists() else None
        if (qc and qc.group(1)) == (ch and ch.group(1)):
            n += 1
    if n == 0:
        return None
    h, m = map(int, slots[min(n, len(slots) - 1)].split(":"))
    h += 2 * max(0, n - (len(slots) - 1))
    if h > 23:
        h, m = 23, 30
    return f"{day[:4]}-{day[4:6]}-{day[6:8]}T{h:02d}:{m:02d}"


def build_meta(pr: Project, at: str | None = None, privacy: str | None = None) -> tuple[dict, dict]:
    s, p = settings(pr), pack(pr)
    when = publish_at(s, at or slot_at(pr, s))
    status = {"privacyStatus": "private" if when else (privacy or s["privacy"]), "selfDeclaredMadeForKids": bool(s["made_for_kids"]),
              "license": s["license"], "embeddable": bool(s["embeddable"]), "publicStatsViewable": bool(s["public_stats"])}
    if s.get("synthetic_media"):   # '변경되거나 합성된 콘텐츠' 고지 (실제처럼 보이는 합성이 있을 때만)
        status["containsSyntheticMedia"] = True
    if when:
        status["publishAt"] = when
    from .channelops import chapter_problems   # 진행 바 챕터 조건 (2026-11-23 사용자: "영상바에 타임라인이 안나타나더라고")
    probs = chapter_problems(p["description"], 0)
    if probs:
        print(f"[yt-publish] ⚠ 진행 바 챕터가 안 붙을 설명란: {'; '.join(probs)} — youtube.md 의 📌 챕터를 고치세요 (00:00 시작·3개 이상·각 10초 이상)")
    meta = {"snippet": {"title": p["title"], "description": p["description"], "tags": p["tags"], "categoryId": str(s["category_id"]),
                        "defaultLanguage": s["default_language"], "defaultAudioLanguage": s["default_language"]},
            "status": status}
    return meta, s


def auto_thumb(pr: Project, thumb: str) -> str:
    """--thumb auto: thumbnail 단계가 고른 것(05_edit/thumbnail_pick.json, docs/49·55 근거 점수), 없으면 A (2026-11-20 사용자)."""
    if thumb != "auto":
        return thumb
    f = pr.dir("edit") / "thumbnail_pick.json"
    try:
        return json.loads(f.read_text(encoding="utf-8")).get("pick") or "A"
    except Exception:  # noqa: BLE001
        return "A"


def lab_gate(pr) -> None:
    """시장 편은 워크플로 랩 실행기(orchestration.market_episode)의 증명이 있어야 올린다 (2026-12-20 사용자:
    "세개로 갈라지지 않도록 통합하세요 워크플로우 랩으로요"). 05_edit/lab_proof.json 의 final_sha256 = 05_edit/final.mp4.
    12/21 이후 시장 편에만 — 그 전 편(ytflow hybrid·회차 스크립트)은 그대로. 단계마다 통과 기록이 있어야 한다."""
    from . import labepisode
    if not labepisode.required(pr):
        return
    proof = labepisode.load_proof(pr)
    if proof is None:
        raise SystemExit("[yt-publish] 시장 편은 랩 실행기 증명이 필요합니다 — 05_edit/lab_proof.json 없음. "
                         "video-workflow-lab: python -m orchestration.market_episode <작업폴더> 의 out/proof.json (docs/market-episode.md)")
    video = pr.dir("edit") / "final.mp4"
    bad = labepisode.proof_problems(proof, video if video.exists() else None)
    if bad:
        raise SystemExit("[yt-publish] 랩 증명(05_edit/lab_proof.json)이 모자랍니다 — " + " · ".join(bad))


def draft_gate(voice: str | None, privacy: str | None, when: str | None, passed: bool = False) -> None:
    """무료 목소리(edge) 초안은 비공개로만. 공개·일부공개·예약은 사용자가 통과시킨 뒤 만든 ElevenLabs 판만 (2026-12-22 사용자)."""
    if voice == "edge" and (when or privacy not in (None, "private")):
        raise SystemExit("[yt-publish] 무료 목소리 초안은 비공개로만 올립니다 — 사용자 통과(review --pass) 뒤 "
                         "lab-episode --start voice --engine el 로 최종본을 만들어 올리세요")
    if voice == "el" and not passed:
        raise SystemExit("[yt-publish] 사용자 통과 기록이 없는 ElevenLabs 판 — python -m ytflow review <프로젝트> --pass 로 기록된 편만 올리고 예약합니다")


def _retire_draft(old: dict, voice: str | None, rec_p: Path, dry_run: bool) -> dict:
    """올려 둔 무료 목소리 초안을 ElevenLabs 최종본으로 바꿀 때: 초안 기록을 따로 남기고 새로 올린다 (초안 영상은 지우지 않음)."""
    if not (old.get("video_id") and old.get("voice") == "edge" and voice == "el"):
        return old
    if not dry_run:
        rec_p.replace(rec_p.with_name("youtube_publish_draft.json"))
    return {}


def run(project: str, at: str | None = None, privacy: str | None = None, dry_run: bool = False, thumb: str = "auto", resume: bool = False,
        update_meta: bool = False, delete: str | None = None) -> dict:
    pr = Project.open(project)
    edir = pr.dir("edit")
    rec_p = edir / "youtube_publish.json"
    old = json.loads(rec_p.read_text(encoding="utf-8")) if rec_p.exists() else {}
    if delete:   # 사용자가 지우라고 한 영상만 (영구 삭제 — 되돌릴 수 없음, 2026-11-27 사용자: 다모다란 1판 "지워주시고")
        if dry_run:
            print(f"[yt-publish] 삭제 미리 보기 (지우지 않음): {delete}")
            return {"delete": delete}
        tok = _token(settings(pr).get("credentials"))
        _req(tok, "DELETE", f"{API}/videos?id={delete}")
        old.setdefault("deleted", []).append({"video_id": delete, "at": dt.datetime.now(KST).isoformat(timespec="seconds")})
        rec_p.write_text(json.dumps(old, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"[yt-publish] 삭제함: {delete}")
        return old
    thumb = auto_thumb(pr, thumb)
    if update_meta:
        if not old.get("video_id"):
            raise SystemExit("[yt-publish] --update-meta: 아직 올린 영상이 없습니다 (youtube_publish.json 의 video_id)")
        return _update_meta(pr, old, rec_p, dry_run, privacy, at)
    from . import labepisode
    voice = labepisode.voice(labepisode.load_proof(pr))
    if not resume and old.get("voice") == "edge" and voice == "el":
        lab_gate(pr)   # 새 판의 증명과 사용자 통과가 맞을 때만 초안 기록을 옮김
        draft_gate(voice, "private", None, labepisode.user_passed(pr))
        old = _retire_draft(old, voice, rec_p, dry_run)
    if old.get("video_id") and not dry_run:
        if not resume:
            raise SystemExit(f"[yt-publish] 이미 올림: {rec_p} (못 한 단계만 다시: --resume / 새로 올리려면 이 파일을 지우세요)")
        return _resume(pr, old, rec_p, thumb)
    lab_gate(pr)
    meta, s = build_meta(pr, at, privacy)
    draft_gate(voice, meta["status"]["privacyStatus"], meta["status"].get("publishAt"), labepisode.user_passed(pr))
    video = edir / "final.mp4"
    plan = {"title": meta["snippet"]["title"], "privacy": meta["status"]["privacyStatus"], "publishAt": meta["status"].get("publishAt"),
            "category": meta["snippet"]["categoryId"], "tags": len(meta["snippet"]["tags"]),
            "thumbnail": f"thumbnail_{thumb}.png", "playlist": (s.get("playlists") or {}).get(kind_of(pr)), "captions": bool(s["captions"])}
    # 일부공개·(예약 없는) 비공개는 검토용 — 공개 재생목록에 넣으면 목록을 통해 남에게 보이므로 넣지 않음 (2026-11-22)
    if plan["privacy"] == "unlisted" or (plan["privacy"] == "private" and not plan["publishAt"]):
        plan["playlist"] = None
    if dry_run:
        print("[yt-publish] 미리 보기 (올리지 않음):\n" + json.dumps(plan, ensure_ascii=False, indent=1))
        return plan
    if not video.exists():
        raise SystemExit(f"[yt-publish] 영상 없음: {video}")
    tok = _token(s.get("credentials"))
    rec = {"project": pr.path.name, **plan, **({"voice": voice} if voice else {}), "steps": []}
    want = s.get("expected_channel")
    if want:   # 권한이 가리키는 채널 확인 — 다른 채널에 잘못 올리지 않게 (2026-11-20: 호기심 편은 '한겹 더 보면')
        me, _ = _req(tok, "GET", "https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true")
        got = [(it.get("snippet") or {}).get("title", "") for it in me.get("items", [])]
        rec["authorized_channel"] = got
        if want.replace(" ", "") not in [g.replace(" ", "") for g in got]:   # 띄어쓰기 차이는 같은 채널 (실제 이름 '한 겹 더 보면')
            rec["blocked"] = f"권한이 가리키는 채널 {got} ≠ 올릴 채널 '{want}' — 올리지 않음 (scripts/youtube_auth.py 로 '{want}' 권한을 따로 받아야 함)"
            rec_p.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
            raise SystemExit("[yt-publish] " + rec["blocked"])
    vid = upload(tok, video, meta)
    rec.update(video_id=vid, url=f"https://youtu.be/{vid}", studio=f"https://studio.youtube.com/video/{vid}/edit")
    rec["steps"].append("upload")
    rec_p.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")   # 업로드 직후 기록 (뒤 단계가 실패해도 중복 업로드 방지)
    for name, fn in (("thumbnail", lambda: thumbnail(tok, vid, edir / f"thumbnail_{thumb}.png") if (edir / f"thumbnail_{thumb}.png").exists() else None),
                     ("captions", lambda: captions(tok, vid, ass_to_srt(edir / "subs.ass")) if s["captions"] and (edir / "subs.ass").exists() else None),
                     ("playlist", lambda: playlist(tok, vid, plan["playlist"]) if plan["playlist"] else None),
                     # 해외 시청자: 영어 제목·설명·자막 (manual/19 §7, 2026-11-30 사용자) — `intl` 로 만든 파일이 있을 때만
                     ("intl", lambda: __import__("ytflow.stages.intl", fromlist=["apply"]).apply(tok, vid, edir)
                      if (edir / "youtube_en.json").exists() or (edir / "subs_en.srt").exists() else None)):
        try:
            fn()
            rec["steps"].append(name)
        except SystemExit as e:   # 썸네일은 전화 인증 안 된 채널이면 거절됨 → 영상은 그대로 두고 기록
            rec.setdefault("warnings", []).append(f"{name}: {e}")
    rec["done_at"] = dt.datetime.now(KST).isoformat(timespec="seconds")
    rec_p.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[yt-publish] {rec['url']} · {plan['privacy']}{' → ' + plan['publishAt'] + ' 공개 예약' if plan['publishAt'] else ''} · {', '.join(rec['steps'])}"
          + (f" · 경고 {len(rec['warnings'])}" if rec.get("warnings") else ""))
    return rec


def _update_meta(pr: Project, rec: dict, rec_p: Path, dry_run: bool = False, privacy: str | None = None,
                 at: str | None = None) -> dict:
    """이미 올린 영상의 제목·설명란·태그를 youtube.md(제목 1번)로 다시 맞춘다 (2026-11-15 사용자: 올린 뒤 제목 C 선택).
    at 을 주면 비공개로 올려 둔 영상을 그 시각 예약 공개로 바꾼다 (2026-11-29 사용자: 본 뒤 예약으로 바꿔 달라고 함)."""
    p, vid = pack(pr), rec["video_id"]
    when = publish_at({}, at) if at and str(at).lower() != "none" else None
    if at and str(at).lower() != "none" and not when:
        raise SystemExit(f"[yt-publish] 예약 시각이 지났거나 5분 안입니다: {at}")
    if when or privacy not in (None, "private"):   # 제목·설명란만 고치거나 비공개로 되돌리는 것은 언제나
        from . import labepisode
        draft_gate(rec.get("voice"), privacy, when, labepisode.user_passed(pr))
    if dry_run:
        print(f"[yt-publish] 제목·설명란·태그 바꾸기 미리 보기 (바꾸지 않음): {vid} → {p['title']}"
              + (f" · 공개 상태 → {privacy}" if privacy else "") + (f" · 예약 공개 → {when}" if when else ""))
        return {"video_id": vid, "title": p["title"], "privacy": privacy, "publishAt": when}
    tok = _token(settings(pr).get("credentials"))
    if when:   # 비공개 → 예약 공개 (예약은 privacyStatus private + publishAt)
        cur_s, _ = _req(tok, "GET", f"{API}/videos?part=status&id={vid}")
        if not cur_s.get("items"):
            raise SystemExit(f"[yt-publish] 영상을 찾지 못함: {vid}")
        st = cur_s["items"][0]["status"]
        st.update(privacyStatus="private", publishAt=when)
        st.pop("uploadStatus", None), st.pop("failureReason", None), st.pop("rejectionReason", None)
        _req(tok, "PUT", f"{API}/videos?part=status", {"id": vid, "status": st})
        rec.setdefault("privacy_history", []).append(rec.get("privacy"))
        rec.update(privacy="private", publishAt=when)
        privacy = None
    if privacy:   # 공개 상태 바꾸기 (2026-11-15 사용자: 기존 영상을 일부 공개로) — 예약 공개는 지움
        cur_s, _ = _req(tok, "GET", f"{API}/videos?part=status&id={vid}")
        if not cur_s.get("items"):
            raise SystemExit(f"[yt-publish] 영상을 찾지 못함: {vid}")
        st = cur_s["items"][0]["status"]
        st["privacyStatus"] = privacy
        st.update(publishAt=None), st.pop("uploadStatus", None), st.pop("failureReason", None), st.pop("rejectionReason", None)   # publishAt 을 빼기만 하면 예약이 남음 (2026-11-21)
        _req(tok, "PUT", f"{API}/videos?part=status", {"id": vid, "status": st})
        rec.setdefault("privacy_history", []).append(rec.get("privacy"))
        rec["privacy"] = privacy
    cur, _ = _req(tok, "GET", f"{API}/videos?part=snippet&id={vid}")
    if not cur.get("items"):
        raise SystemExit(f"[yt-publish] 영상을 찾지 못함: {vid}")
    sn = cur["items"][0]["snippet"]
    sn.update(title=p["title"], description=p["description"], tags=p["tags"])
    sn.pop("thumbnails", None), sn.pop("localized", None), sn.pop("channelTitle", None), sn.pop("publishedAt", None), sn.pop("channelId", None)
    _req(tok, "PUT", f"{API}/videos?part=snippet", {"id": vid, "snippet": sn})
    rec.setdefault("title_history", []).append(rec.get("title"))
    rec["title"] = p["title"]
    rec["meta_updated_at"] = dt.datetime.now(KST).isoformat(timespec="seconds")
    rec_p.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[yt-publish] 제목·설명란·태그 바꿈: {rec['url']} → {p['title']}")
    return rec


def _resume(pr: Project, rec: dict, rec_p: Path, thumb: str) -> dict:
    """이미 올린 영상에 빠진 단계(썸네일·자막·재생목록)만 다시."""
    s, edir, vid, tok = settings(pr), pr.dir("edit"), rec["video_id"], _token(settings(pr).get("credentials"))
    steps = {"thumbnail": lambda: thumbnail(tok, vid, edir / f"thumbnail_{thumb}.png"),
             "captions": lambda: captions(tok, vid, ass_to_srt(edir / "subs.ass")),
             "playlist": lambda: playlist(tok, vid, rec["playlist"]) if rec.get("playlist") else None}
    rec["warnings"] = []
    for name, fn in steps.items():
        if name in rec["steps"]:
            continue
        try:
            fn()
            rec["steps"].append(name)
        except SystemExit as e:
            rec["warnings"].append(f"{name}: {e}")
    rec["resumed_at"] = dt.datetime.now(KST).isoformat(timespec="seconds")
    rec_p.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[yt-publish] 다시: {', '.join(rec['steps'])}" + (f" · 경고 {len(rec['warnings'])}" if rec["warnings"] else ""))
    return rec


def request_github(project: str, at: str | None = None, privacy: str | None = None, thumb: str = "auto", resume: bool = False,
                   update_meta: bool = False, delete: str | None = None) -> None:
    """GitHub Actions 에 올리기를 맡긴다: publish/<프로젝트> 브랜치에 요청 파일 하나를 올리면 워크플로가 Release 영상을 받아 올린다."""
    import subprocess
    import tempfile
    root = config.ROOT
    pr = Project.open(project)
    if not (resume or update_meta or delete):
        lab_gate(pr)
    thumb = auto_thumb(pr, thumb)   # 요청 파일에 실제로 올릴 썸네일 글자를 남김
    name = pr.path.name
    if not (pr.dir("edit") / "youtube.md").exists():
        raise SystemExit("[yt-publish] 05_edit/youtube.md 가 없습니다 — 먼저 python -m ytflow yt-pack " + name)
    if not (resume or update_meta or delete):
        from . import labepisode
        st = build_meta(pr, at, privacy)[0]["status"]
        draft_gate(labepisode.voice(labepisode.load_proof(pr)), st["privacyStatus"], st.get("publishAt"), labepisode.user_passed(pr))
    if update_meta and ((at and str(at).lower() != "none") or privacy not in (None, "private")):   # 거절될 예약을 '요청함'으로 끝내지 않게 여기서 먼저
        from . import labepisode
        rec_p = pr.dir("edit") / "youtube_publish.json"
        draft_gate((json.loads(rec_p.read_text(encoding="utf-8")) if rec_p.exists() else {}).get("voice"), privacy, at, labepisode.user_passed(pr))
    resume = resume or update_meta or bool(delete)   # 이미 올린 영상: 영상 파일은 다시 받지 않음
    if not resume and not (pr.dir("edit") / "release.json").exists():
        raise SystemExit("[yt-publish] 영상이 GitHub Release 에 없습니다 — 먼저 보존: python -m ytflow upload " + name + " --to github (Drive 에 보존했으면 yt-publish --via here)")
    req = json.dumps({"project": name, "at": at, "privacy": privacy, "thumb": thumb, "resume": resume, "update_meta": update_meta, "delete": delete}, ensure_ascii=False)
    work = Path(tempfile.mkdtemp(prefix="ytflow-pub-"))
    (work / "req.json").write_text(req, encoding="utf-8")
    env = dict(os.environ, GIT_INDEX_FILE=str(work / "index"))
    g = lambda *a: subprocess.run(["git", *a], cwd=root, env=env, capture_output=True, text=True, check=True).stdout.strip()
    # 임시 index 는 저장소 크기만큼 커서(수백 MB~1GB) 남기면 C 드라이브가 참 → 끝나면 반드시 지움 (2026-11-24 임시 폴더 9개·약 8GB 로 C 0MB)
    try:
        g("read-tree", "HEAD")
        g("update-index", "--add", "--cacheinfo", f"100644,{g('hash-object', '-w', str(work / 'req.json'))},_publish/{name}.json")
        commit = g("commit-tree", g("write-tree"), "-p", "HEAD", "-m", f"publish: {name} (Actions 가 유튜브에 올리고 이 브랜치를 지움)")
        r = subprocess.run(["git", "push", "-f", "origin", f"{commit}:refs/heads/publish/{name}"], cwd=root, capture_output=True, text=True)
    finally:
        import shutil
        shutil.rmtree(work, ignore_errors=True)
    if r.returncode:
        raise SystemExit(r.stderr[-600:])
    print(f"[yt-publish] GitHub Actions 에 요청함 → 몇 분 뒤 05_edit/youtube_publish.json 이 main 에 기록됩니다 (Actions 탭 'youtube-publish')")
