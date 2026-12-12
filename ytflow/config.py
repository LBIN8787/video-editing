from __future__ import annotations

import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = ROOT / "config"
PROMPT_DIR = ROOT / "prompts"
DATA_DIR = ROOT / "data"          # 벤치마킹 원자료 / 스타일 프로필
PROJECTS_DIR = ROOT / "projects"  # 영상 1편 = 프로젝트 폴더 1개 (기획 문서가 git 에 남도록 저장소 안, docs/09-storage.md)
# 내려받은 자료·캡처·완성 영상은 Google Drive (2026-11-15~): 환경변수 YTFLOW_DRIVE = Drive 안 ytflow 폴더
# (PC: Google Drive for desktop 의 예 "G:\내 드라이브\ytflow"). 없으면 None.
DRIVE_DIR = Path(os.environ["YTFLOW_DRIVE"]).expanduser() if os.environ.get("YTFLOW_DRIVE") else None
# 캐시(받은 자료·음성 캐시·측정 결과): YTFLOW_CACHE_DIR > YTFLOW_DRIVE\cache > 저장소 .cache
if os.environ.get("YTFLOW_CACHE_DIR"):
    CACHE_DIR = Path(os.environ["YTFLOW_CACHE_DIR"]).expanduser()
elif DRIVE_DIR:
    CACHE_DIR = DRIVE_DIR / "cache"
else:
    CACHE_DIR = ROOT / ".cache"
STYLES_DIR = ROOT / "styles"      # 편집 스타일 라이브러리 (스타일 1개 = 폴더 1개)
CHANNELS_DIR = ROOT / "channels"  # 운영 채널 (채널 1개 = 폴더 1개: channel.yaml · episodes.md)
FORMATS_DIR = ROOT / "formats"    # 영상 형식: longform(장편 칼럼·보고서) | shorts(짧은 안내)


_OVERRIDE: dict = {}


def set_project_override(path: Path) -> None:
    """프로젝트 폴더의 edit.yaml 을 pipeline.yaml 위에 덮어쓴다 (예: style: paper)."""
    global _OVERRIDE
    _OVERRIDE = (yaml.safe_load(path.read_text(encoding="utf-8")) or {}) if path.exists() else {}


def _merge(a: dict, b: dict) -> dict:
    out = dict(a)
    for k, v in b.items():
        out[k] = _merge(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out


def load(name: str) -> dict:
    with open(CONFIG_DIR / f"{name}.yaml", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    if name == "pipeline":
        data = _merge(data, _OVERRIDE)
        style = (data.get("edit") or {}).get("style", "sixsigma")
        # styles.<이름> 블록이 있으면 edit 위에 겹친다 → 스타일 전환이 한 줄로 끝난다
        data["edit"] = _merge(data.get("edit") or {}, (data.get("styles") or {}).get(style) or {})
        data["edit"]["style"] = style
        # 화풍 목록 (styles/looks.yaml): edit.yaml 의 look.motion → 그래픽 스킨. skin 을 직접 적은 프로젝트는 그대로
        lk = _OVERRIDE.get("look") or (_OVERRIDE.get("edit") or {}).get("look") or {}
        if lk.get("motion") and not (_OVERRIDE.get("edit") or {}).get("skin"):
            from .stages import looks as _looks
            sk = _looks.skin_for(lk["motion"])
            if sk:
                data["edit"]["skin"] = sk
    return data


def prompt(name: str) -> str:
    text = (PROMPT_DIR / f"{name}.md").read_text(encoding="utf-8")
    if name in {"script", "shorts_script"}:
        manual = (ROOT / "manual" / "README.md").read_text(encoding="utf-8")
        heading = "### 대본 구성과 재작성 기준"
        section = manual.split(heading, 1)[1].split("\n## ", 1)[0]
        text += "\n\n" + heading + section
    return text


def style_profile() -> dict:
    """benchmark 단계가 만든 스타일 프로필. 없으면 빈 dict."""
    import json

    p = DATA_DIR / "style_profile.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


# 편집 스타일 계열: 대본의 화면 문법과 점검 기준이 계열마다 다르다
FAMILIES = {
    "source": "원본 소스형 — 인터뷰·실적발표·키노트 원본 영상 + 자막 + 중간 핵심요약 애니메이션 (식스시그마)",
    "infographic": "자체 제작 인포그래픽형 — 도식·차트·비유 그림을 직접 그려 설명 (미주일기, 머니크루)",
    "shorts": "세로 쇼츠 — 9:16, 고정 훅 + 큰 자막",
}
_RENDERER_FAMILY = {"sixsigma": "source", "paper": "infographic", "flat": "infographic", "shorts": "shorts"}


def style_family(edit: dict | None = None) -> str:
    """edit.family 가 있으면 그것, 없으면 렌더러로 추정 (sixsigma→source, paper·flat→infographic)."""
    edit = edit if edit is not None else (load("pipeline").get("edit") or {})
    return edit.get("family") or _RENDERER_FAMILY.get(edit.get("style", ""), "source")


def channel(cid: str) -> dict:
    f = CHANNELS_DIR / cid / "channel.yaml"
    if not f.exists():
        raise SystemExit(f"채널이 없습니다: {cid} (python -m ytflow channels)")
    return yaml.safe_load(f.read_text(encoding="utf-8")) or {}


def video_format() -> str:
    """longform | shorts. 프로젝트 edit.yaml 의 format, 없으면 렌더러로 추정."""
    data = load("pipeline")
    return data.get("format") or ("shorts" if (data.get("edit") or {}).get("style") == "shorts" else "longform")
