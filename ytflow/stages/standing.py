"""영구 검사 — 사용자가 되풀이해서 지적한 것을 렌더 전에 막는다 (2026-12-11, 브로드컴 편).

사용자: "브로드컴 컨퍼런스콜이나 발언 좀 길게 다뤄달라고 제발", "저희의 해석이라고 말하지 말라는거야",
        "처음엔 그냥 더빙하라햇는데 왜 풀더빙된건지", "제발 옛날 보다는 최신내용 다뤄달라 했잖아", "임시방편이 아니라 앞으로도 그렇게 해달라고".
원인: 매뉴얼 글·검사 '참고'로만 있어서 지켜지지 않았다(발언 비중 참고 표시 6%·20초 상한이 자료표·코드에 남음·통과 전 ElevenLabs).
여기서 하는 일 (guards.scorecard 가 MUST 로 부름 — check G4·렌더 전 gate 에서 멈춤):

  (① 발언 비중·② 가설 표기·④ 통과 전 ElevenLabs 는 v193 의 guards `bite-share-low`·`hypothesis-wording`·G6 MUST 가 맡음)
  ③ time_caps     — 자료표·대본에 발언 구간 시간 상한이 있으면 멈춤 (12-10 폐지)
  ⑤ latest_axis   — 같은 인물·회사의 더 새로운 자료(실적 콜·공시·새 인터뷰)가 있는데 옛 발언이 축이면 멈춤
  + approvals     — D2(대본) 승인 기록 없이 렌더하지 않음. 시장 영상의 승인자는 모델 검수(D1 Opus 판단 · D2 Opus 5.5 · D3·D4 업로드 직전 Fable 최종 검수 한 번 — 나머지 검수는 Opus, 12-11 사용자: 사람 개입 없이 비공개 업로드까지) — python -m ytflow user-ok <프로젝트> D2 --quote "Opus 5.5 판정 원문"

끄는 법은 '이유를 장부에 남기는 것'뿐입니다 (hybrid.json 의 speech_waiver·latest_waiver — 값에는 사용자 승인 문구를 그대로).
"""
from __future__ import annotations

import datetime as dt
import json
import re
from pathlib import Path

from .. import config

LATEST_WINDOW_DAYS = 14     # 가장 새 자료에서 이 기간 안의 발언이 발언 시간의 절반 이상이어야 '최신이 축'
ENFORCE_FROM = "20261211"   # 이 날짜부터 만든 편(또는 approvals.json 에 enforce:true)은 D2 승인 없이 렌더하지 않음

# ② 우리가 말하는 판단·해석 (12-11: '가설'이라고만 말한다)
# ③ 발언 구간 길이 상한 (12-10 폐지) — 폐지·정정을 알리는 줄은 통과
CAP_PAT = re.compile(r"(구간|발언|원본|bite|인용|방송사)[^\n]{0,30}?\d{1,3}\s*초\s*(이내|안팎|안에|제한|상한|넘지|까지만)|\d{1,3}\s*초\s*(이내|제한|상한)[^\n]{0,14}(구간|발언|원본|bite|인용)")
CAP_OK = re.compile(r"폐지|정정|상한을? 두지 않|상한 없|제한 없|길이 제한은|없앴|'?v1 기록")
DOC_FILES = [("01_research", "factsheet.md"), ("02_script", "cuts_notes.md"), ("02_script", "shotlist_kst.md"),
             ("02_script", "script_plan.md"), ("02_script", "elements.md"), ("02_script", "intent.md")]
# ⑤ 새 자료로 치는 줄 (자료 지도 표) — 해설·매체 반응은 새 자료가 아님
NEW_KIND = re.compile(r"콜|공시|8-K|10-Q|10-K|보도자료|인터뷰|연설|청문|전사본|실적|주주 ?서한|기자회견")
NOT_NEW = re.compile(r"해설|매체|유튜버|보도 ?(요약|프레임)|논평|칼럼|예정|판가름|발표 예정")
DATE = re.compile(r"(20\d\d)[.\-/](\d{1,2})[.\-/](\d{1,2})")


def _load(p: Path):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return None


def _read(p: Path) -> str:
    return p.read_text(encoding="utf-8") if p.exists() else ""


def _d(m) -> dt.date | None:
    try:
        return dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    except Exception:
        return None


# ── ③ ────────────────────────────────────────────────────────────────
def time_caps(path: Path) -> list[str]:
    out = []
    for d, f in DOC_FILES:
        for i, line in enumerate(_read(path / d / f).splitlines(), 1):
            if CAP_PAT.search(line) and not CAP_OK.search(line):
                out.append(f"{d}/{f}:{i} '{line.strip()[:70]}'")
    spec = _load(path / "02_script" / "hybrid.json") or {}
    for s in spec.get("scenes", []):
        for fld in ("label", "note", "notes", "why"):
            v = s.get(fld)
            if isinstance(v, str) and CAP_PAT.search(v) and not CAP_OK.search(v):
                out.append(f"hybrid.json 장면 {s.get('id')} {fld}: '{v[:60]}'")
    return out


# ── ⑤ ────────────────────────────────────────────────────────────────
def newest_material(path: Path) -> tuple[dt.date | None, str]:
    """팩트시트 '## 자료 지도' 표에서 가장 새 '자료'(콜·공시·인터뷰·보도자료…) 날짜."""
    s = _read(path / "01_research" / "factsheet.md")
    m = re.search(r"## 자료 지도[^\n]*\n(.*?)(?=\n## |\Z)", s, re.S)
    best, what = None, ""
    for line in (m.group(1).splitlines() if m else []):
        if not line.startswith("|") or NOT_NEW.search(line[:80]) or not NEW_KIND.search(line):
            continue
        dm = DATE.search(line)
        d = _d(dm) if dm else None
        if d and d <= dt.date.today() and (best is None or d > best):
            best, what = d, line.strip("| ")[:80]
    return best, what


def speech_dates(path: Path, spec: dict, durs: dict) -> list[tuple[dt.date | None, float, str]]:
    """bite 장면마다 (원본 공개 날짜, 길이초, 장면 id). 날짜는 label 의 첫 YYYY.MM.DD."""
    out = []
    for s in spec.get("scenes", []):
        if s.get("type") != "bite":
            continue
        dm = DATE.search(s.get("label", "") or "")
        out.append((_d(dm) if dm else None, float(durs.get(s.get("id"), 0.0)), str(s.get("id"))))
    return out


def latest_axis(path: Path, spec: dict, durs: dict) -> tuple[bool, str]:
    newest, what = newest_material(path)
    if not newest:
        return True, "자료 지도에 새 자료 줄 없음(판단 못 함)"
    sp = speech_dates(path, spec, durs)
    tot = sum(x[1] for x in sp)
    if tot <= 0:
        return True, "발언 장면 없음"
    near = sum(x[1] for x in sp if x[0] and (newest - x[0]).days <= LATEST_WINDOW_DAYS)
    ok = near / tot >= 0.5
    old = sorted({x[0].isoformat() for x in sp if x[0] and (newest - x[0]).days > LATEST_WINDOW_DAYS})
    return ok, (f"가장 새 자료 {newest} ({what}) · 발언 시간 중 그 시기 {near / tot:.0%} · 옛 발언 날짜 {old}")


# ── 승인 기록 · ④ ───────────────────────────────────────────────────
def _appr_file(path: Path) -> Path:
    return path / "01_research" / "approvals.json"


def approvals(path: Path) -> dict:
    return _load(_appr_file(path)) or {}


def record_approval(path: Path, gate: str, quote: str) -> Path:
    if gate not in ("D1", "D2", "D3", "D4"):
        raise SystemExit("gate 는 D1·D2·D3·D4 중 하나")
    if len(quote.strip()) < 2:
        raise SystemExit("--quote 에 그 승인을 말한 원문을 적으세요 (승인한 쪽의 판정 원문 — 사용자 말 또는 Opus 5.5·Fable 판정). 근거 없는 빈 승인은 기록하지 않습니다")
    d = approvals(path)
    d.setdefault("enforce", True)
    d[gate] = {"quote": quote.strip(), "at": dt.datetime.now().isoformat(timespec="minutes")}
    f = _appr_file(path)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
    return f


def enforced(path: Path) -> bool:
    a = approvals(path)
    if a.get("enforce"):
        return True
    m = re.match(r"(\d{8})-", path.name)
    return bool(m and m.group(1) >= ENFORCE_FROM)


def require_d2(path: Path, what: str = "렌더") -> None:
    if enforced(path) and not approvals(path).get("D2"):
        raise SystemExit(
            f"[standing] {what} 멈춤: D2(대본) 승인 기록이 없습니다 ({_appr_file(path).relative_to(config.ROOT)}).\n"
            "        D2 에 발언 구간 목록·발언/설명 시간·옛 발언과 달라진 점을 보이고, 대본을 쓰지 않은 Opus 5.5 가 통과시킨 뒤:\n"
            f'        python -m ytflow user-ok {path.name} D2 --quote "<Opus 5.5 의 판정 원문>"  (대본을 쓴 세션은 자기 대본을 승인하지 않고, 별도 Opus 5.5 검수가 판정합니다)')
