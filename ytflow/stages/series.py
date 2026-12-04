"""이어 보기 묶음 — channels/<채널>/series.yaml 의 같은 묶음 편끼리 설명란 링크·재생목록으로 잇는다.

2026-12-04 사용자: "1편이나 구리편 등등 나중에 업로드 할 때 연관동영상에 뜨도록 해주세요"
유튜브 '관련 영상'은 알고리즘이 정한다. 우리가 걸 수 있는 신호: 설명란 링크(📺 이어 보기)·같은 재생목록·최종 화면·카드.
최종 화면·카드는 YouTube Data API 에 없어 스튜디오에서 사람 손으로 (docs/24).
"""
from __future__ import annotations

import json
from pathlib import Path

from .. import config

HEAD = "📺 이어 보기"


def _files():
    return sorted((config.ROOT / "channels").glob("*/series.yaml"))


def _load(path: Path) -> list[dict]:
    import yaml
    return (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).get("series") or []


def find(project_name: str) -> tuple[dict, Path] | tuple[None, None]:
    for f in _files():
        for s in _load(f):
            if any(e.get("project") == project_name for e in s.get("episodes") or []):
                return s, f
    return None, None


def by_id(sid: str) -> tuple[dict, Path] | tuple[None, None]:
    for f in _files():
        for s in _load(f):
            if s.get("id") == sid:
                return s, f
    return None, None


def _title(e: dict) -> str:
    """편 제목: 이 저장소의 youtube_publish.json → 없으면 series.yaml 의 title → 짧은 이름."""
    rec = config.ROOT / "projects" / str(e.get("project")) / "05_edit" / "youtube_publish.json"
    if rec.exists():
        try:
            return json.loads(rec.read_text(encoding="utf-8")).get("title") or e.get("title") or e.get("short", "")
        except Exception:  # noqa: BLE001
            pass
    return e.get("title") or e.get("short", "")


def block(project_name: str) -> list[str]:
    """설명란에 넣을 '📺 이어 보기' 줄들 — 같은 묶음의 다른 편(올린 것만), 묶음 순서대로."""
    s, _ = find(project_name)
    if not s:
        return []
    rows = [f"- {e.get('short', '')} — {_title(e)}: https://youtu.be/{e['video']}"
            for e in s.get("episodes") or [] if e.get("video") and e.get("project") != project_name]
    return [HEAD] + rows if rows else []


def replace_block(desc: str, lines: list[str]) -> str:
    """설명란의 기존 '📺 이어 보기' 단락을 새 줄로 바꾼다(없으면 첫 단락 뒤에 넣음)."""
    paras = desc.split("\n\n")
    new = "\n".join(lines)
    for i, p in enumerate(paras):
        if p.lstrip().startswith(HEAD):
            if new:
                paras[i] = new
            else:
                paras.pop(i)
            return "\n\n".join(paras)
    if not new:
        return desc
    return "\n\n".join(paras[:1] + [new] + paras[1:])


def record_video(project_name: str, vid: str) -> None:
    """올린 편의 video 를 series.yaml 에 적는다 (글자 그대로 한 줄 고침 — 주석 보존)."""
    s, f = find(project_name)
    if not s:
        return
    lines = f.read_text(encoding="utf-8").splitlines(keepends=True)
    import re
    for i, ln in enumerate(lines):
        if f"project: {project_name}" in ln:
            if "video:" in ln:
                lines[i] = re.sub(r"video:\s*[\w-]*", f"video: {vid}", ln)
            else:
                lines[i] = ln.replace("}", f", video: {vid}}}", 1)
            break
    f.write_text("".join(lines), encoding="utf-8")


def sync(sid_or_project: str, dry_run: bool = False) -> list[str]:
    """묶음의 올린 편 모두 설명란 '이어 보기'를 지금 목록으로 맞춘다 (API 로 현재 설명란을 읽어 그 단락만 바꿈)."""
    from . import ytpublish as yp
    s, _ = by_id(sid_or_project)
    if not s:
        s, _ = find(Path(sid_or_project).name)
    if not s:
        raise SystemExit(f"[series] 묶음을 찾지 못함: {sid_or_project} (channels/*/series.yaml)")
    tok = None if dry_run else yp._token(None)
    done = []
    for e in s.get("episodes") or []:
        vid = e.get("video")
        if not vid:
            continue
        lines = block(e["project"])
        if dry_run:
            print(f"[series] {e.get('short')} ({vid}) ← " + " | ".join(lines[1:]))
            continue
        cur, _ = yp._req(tok, "GET", f"{yp.API}/videos?part=snippet&id={vid}")
        if not cur.get("items"):
            print(f"[series] ⚠ 영상 없음(지워졌나): {vid}")
            continue
        sn = cur["items"][0]["snippet"]
        nd = replace_block(sn.get("description", ""), lines)
        if nd == sn.get("description", ""):
            continue
        sn["description"] = nd[:5000]
        for k in ("thumbnails", "localized", "channelTitle", "publishedAt", "channelId"):
            sn.pop(k, None)
        yp._req(tok, "PUT", f"{yp.API}/videos?part=snippet", {"id": vid, "snippet": sn})
        done.append(vid)
        print(f"[series] 설명란 이어 보기 갱신: {e.get('short')} https://youtu.be/{vid}")
    return done
