"""렌더 재료 보관 — 세션이 바뀌어도 그려 둔 장면·목소리를 다시 쓰기 (2026-12-04)

사용자: "매번 렌더하느라 두시간 이후 수정 두시간". 원인: 클라우드 세션은 매번 빈 컴퓨터에서 시작해
04_assets/hb_*.mp4(장면 영상)·03_voice(목소리)·.cache/elevenlabs(목소리 캐시)가 없다 → 한 줄만 고쳐도
장면 20개를 전부 다시 그리고, ElevenLabs 목소리도 다시 산다(크레딧).

여기서는 그 재료를 Drive(`gdrive:ytflow/cache/render/<프로젝트>/`)에 두고
렌더 시작 때 내려받고(pull), 장면을 그린 뒤 올린다(push). 바뀐 파일만 오간다(rclone copy).

- PC(YTFLOW_DRIVE 가 있거나 rclone 설정이 없을 때)는 아무것도 하지 않는다 — PC 디스크에 그대로 남으므로.
- 클라우드: 환경 변수 RCLONE_CONFIG_GDRIVE_TYPE=drive, RCLONE_CONFIG_GDRIVE_TOKEN=<JSON> (docs/09 §2, docs/86).
- 장면 영상과 지문(.sig)은 함께 오간다 → Drive 의 영상과 지문이 늘 짝이라, 입력이 같을 때만 다시 쓴다.
"""
from __future__ import annotations

import os
import platform
import shutil
import subprocess
import zipfile
from pathlib import Path

from .. import config
from ..project import Project

REMOTE = os.environ.get("YTFLOW_RENDER_CACHE", "gdrive:ytflow/cache")


def _bin() -> str | None:
    b = shutil.which("rclone")
    if b:
        return b
    local = config.ROOT / "tools" / "bin" / "rclone"
    if local.exists():
        return str(local)
    if platform.system() != "Linux":
        return None
    try:   # 클라우드 컨테이너: 한 번 받아 tools/bin 에 (커밋 안 함)
        import urllib.request
        z = config.ROOT / "tools" / "bin" / "rclone.zip"
        z.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve("https://downloads.rclone.org/rclone-current-linux-amd64.zip", z)
        with zipfile.ZipFile(z) as zf:
            name = next(n for n in zf.namelist() if n.endswith("/rclone"))
            local.write_bytes(zf.read(name))
        local.chmod(0o755)
        z.unlink()
        return str(local)
    except Exception as e:  # noqa: BLE001
        print(f"[render-cache] rclone 받기 실패: {e}")
        return None


def enabled() -> bool:
    if os.environ.get("YTFLOW_RENDER_CACHE", "") == "off":
        return False
    return bool(os.environ.get("RCLONE_CONFIG_GDRIVE_TOKEN") or os.environ.get("RCLONE_CONFIG"))


def _run(args: list[str]) -> bool:
    b = _bin()
    if not b:
        return False
    r = subprocess.run([b, *args, "--fast-list", "--transfers", "8", "--checkers", "16", "-q"],
                       capture_output=True, text=True)
    if r.returncode:
        print(f"[render-cache] {' '.join(args[:3])} 실패: {(r.stderr or r.stdout)[-300:]}")
    return r.returncode == 0


def _pairs(project: Project) -> list[tuple[Path, str, list[str]]]:
    p = project.path.name
    return [
        (project.dir("assets"), f"{REMOTE}/render/{p}/assets", ["--include", "hb_*.mp4", "--include", "hb_*.sig"]),
        (project.dir("voice"), f"{REMOTE}/render/{p}/voice", []),
        (config.CACHE_DIR / "elevenlabs", f"{REMOTE}/elevenlabs", []),
    ]


def pull(project: Project) -> None:
    if not enabled():
        return
    for local, remote, inc in _pairs(project):
        local.mkdir(parents=True, exist_ok=True)
        _run(["copy", remote, str(local), *inc])
    n = len(list(project.dir("assets").glob("hb_*.mp4")))
    print(f"[render-cache] 내려받음: 장면 영상 {n}개 (바뀐 장면만 다시 그림)")


def push(project: Project) -> None:
    if not enabled():
        return
    for local, remote, inc in _pairs(project):
        if local.exists():
            _run(["copy", str(local), remote, *inc])
    print("[render-cache] 올림: 장면 영상·목소리 (다음 세션에서 다시 씀)")
