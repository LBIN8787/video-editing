"""PC 정기 작업 실행기. 작업별 격리, 최신성 확인과 비공개 검수 경계를 유지한다.

    python scripts/local_routine.py <job> [--dry-run]
    python scripts/local_routine.py --list
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import os
import re
import shutil
import subprocess
import sys
import time
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# 작업 폴더·임시 파일: C 드라이브 X, D 드라이브에 새 파일 X (AGENTS.md 저장 위치) → E: (Codex 작업 폴더와 같은 드라이브)
WORK = Path(os.environ.get("YTFLOW_WORK") or ("E:/ytflow-local" if Path("E:/").exists() else ROOT.parent / "ytflow-local"))
COMMON = """이 PC의 정기 작업 '{title}'이다. 승인된 범위의 결과와 검증을 마치고 한국어로 보고한다.
- 삭제·결제·공개·예약·자격 증명 변경은 기존 승인 범위를 벗어나면 실행하지 않는다. 사용자의 현재 지시가 스킬보다 우선한다.
- 지금 폴더: {wt} (이 작업 전용 git worktree, 브랜치 {branch} = 최신 origin/main). 사용자 폴더 {root} 는 건드리지 않는다.
- 여기는 사용자 PC 다. 클라우드 제약(저장소 붙이기·푸시 권한 확인·유튜브 봇 확인)에 대한 설명은 쓰지 않는다. 안 되는 것이 있으면 보고에 한 줄로만.
- 원본과 큰 파일은 로컬 작업 폴더에 보존하고 git에 넣지 않는다. 임시 파일은 TEMP를 쓴다. Drive 자동 보관과 원본 정리는 하지 않는다.
- 끝나면 이 폴더 맨 위에 LOCAL_RESULT.md 를 쓴다 (git 에 넣지 않음). 형식은 지시문의 '보고' 절.

오늘(한국 시간): {today}

--- 지시문 ({prompt}) ---
"""


class Run:
    def __init__(self, job: str):
        self.job = job
        self.home = WORK / "_local"
        self.logf = self.home / "logs" / f"{job}.log"
        self.logf.parent.mkdir(parents=True, exist_ok=True)

    def log(self, msg: str) -> None:
        line = f"{dt.datetime.now():%Y-%m-%d %H:%M:%S} {msg}"
        print(line, flush=True)
        with self.logf.open("a", encoding="utf-8") as fh:
            fh.write(line + "\n")


def git(wt: Path, *args: str, check: bool = True) -> str:
    r = subprocess.run(["git", "-C", str(wt), *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if check and r.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr.strip()[-400:]}")
    return r.stdout


def load_jobs(base: Path) -> dict:
    import yaml
    return (yaml.safe_load((base / "config" / "local_routines.yaml").read_text(encoding="utf-8")) or {}).get("jobs", {})


def worktree(job: str) -> tuple[Path, str]:
    wt = WORK / f"routine-{job}"
    branch = f"local/{job}"
    git(ROOT, "fetch", "origin", "main")
    wt.parent.mkdir(parents=True, exist_ok=True)
    # 미커밋 파일, 미푸시 커밋, 다른 브랜치가 있으면 기존 폴더를 그대로 남긴다.
    reusable = ((wt / ".git").exists()
                and git(wt, "branch", "--show-current").strip() == branch
                and not git(wt, "status", "--porcelain", "--untracked-files=normal").strip()
                and not git(wt, "rev-list", "origin/main..HEAD").strip())
    if reusable:
        git(wt, "merge", "--ff-only", "--no-overwrite-ignore", "origin/main")
    else:
        if wt.exists() or git(ROOT, "branch", "--list", branch).strip():
            wt = Path(tempfile.mkdtemp(prefix=f"routine-{job}-", dir=WORK))
            branch = "local/" + wt.name
        git(ROOT, "worktree", "add", "-b", branch, str(wt), "origin/main")
    head = git(wt, "rev-parse", "HEAD").strip()
    rem = (git(wt, "ls-remote", "origin", "refs/heads/main").split() or [""])[0]
    if not rem or rem != head:
        raise RuntimeError(f"최신 main 확인 실패 (HEAD {head[:8]} · 원격 {rem[:8]})")
    # 지난 실행에서 생성한 통신 파일만 보관한다. 미디어와 사용자 변경은 건드리지 않는다.
    for name in ("LOCAL_RESULT.md", "ROUTINE_STOP", "DEEP_SCAN.md", "DEEP_WATCH.json"):
        marker = wt / name
        if marker.exists():
            if git(wt, "ls-files", "--", name).strip():
                raise RuntimeError(f"추적 파일과 실행 메모 충돌: {name}")
            hist = WORK / "_local" / "markers"
            hist.mkdir(parents=True, exist_ok=True)
            marker.rename(hist / f"{time.time_ns()}-{job}-{name}")
    return wt, branch


def resume_worktree(job: str, stamp: str, log) -> tuple[Path, str]:
    """멈춘 시장 회차의 작업 폴더를 다시 쓴다. 원격 main 으로 빨리 감기만(충돌·갈라짐이면 멈춤), ROUTINE_STOP 은 보관."""
    found = [p for p in WORK.glob(f"routine-{job}*") if (p / f"MARKET_PLAN_{stamp}.json").is_file()]
    if len(found) != 1:
        raise RuntimeError(f"회차 {stamp} 작업 폴더를 하나로 찾지 못함 ({len(found)}개)")
    wt = found[0]
    branch = git(wt, "branch", "--show-current").strip()
    git(wt, "fetch", "origin", "main")
    if git(wt, "rev-list", "origin/main..HEAD").strip():
        raise RuntimeError("작업 폴더에 원격에 없는 커밋 — 이어 가지 않음")
    r = subprocess.run(["git", "merge", "--ff-only", "origin/main"], cwd=wt, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    head = git(wt, "rev-parse", "HEAD").strip()
    rem = (git(wt, "ls-remote", "origin", "refs/heads/main").split() or [""])[0]
    if r.returncode or head != rem:
        raise RuntimeError(f"작업 폴더를 원격 main 으로 빨리 감지 못함 (HEAD {head[:8]} · 원격 {rem[:8]})")
    stop = wt / "ROUTINE_STOP"
    if stop.exists():
        hist = WORK / "_local" / "markers"
        hist.mkdir(parents=True, exist_ok=True)
        stop.rename(hist / f"{time.time_ns()}-{job}-ROUTINE_STOP")
    log(f"이어 가기 {stamp} · 작업 폴더 {wt} · HEAD = 원격 main {head[:12]}")
    return wt, branch


def market_worktree(job: str, log) -> tuple[Path, str]:
    """Keep the local scheduler checkout intact. worktree() checks remote HEAD."""
    def local():
        return (git(ROOT, "rev-parse", "HEAD").strip(),
                git(ROOT, "status", "--porcelain", "--untracked-files=normal").splitlines())
    before = local()
    log(f"{job} · runner HEAD {before[0][:12]} · 로컬 변경 {len(before[1])}항목 · 별도 작업 폴더 사용")
    wt, branch = worktree(job)
    if before != local():
        raise RuntimeError("작업 폴더 준비 중 runner HEAD 또는 변경 목록이 달라져 보류")
    sha = git(wt, "rev-parse", "HEAD").strip()
    log(f"runner 변경 목록 보존 · 작업 폴더 HEAD = 원격 main {sha[:12]} · {wt}")
    return wt, branch


def find_claude() -> str | None:
    p = shutil.which("claude")
    if p:
        return p
    base = os.environ.get("LOCALAPPDATA", "")
    cands = glob.glob(os.path.join(base, "Claude-Data", "*", "claude-code", "*", "*", "claude.exe")) + \
        glob.glob(os.path.join(base, "AnthropicClaude", "**", "claude.exe"), recursive=True)
    cands.sort(key=os.path.getmtime, reverse=True)
    return cands[0] if cands else None


_READY: dict = {}


def claude_ready(exe: str, env: dict) -> bool:
    """로그인 확인. 종료 코드만 보면 안 됨 — 짧은 답도 'Reached max turns (1)' 로 1 을 돌려줄 때가 있어
    로그인돼 있는데도 Codex 로 넘어갔다(2026-11-25 호기심·심층 감시). 로그인·인증 오류 문구가 있을 때만 '안 됨'. 한 번 확인하면 이번 실행 동안 기억."""
    if exe in _READY:
        return _READY[exe]
    try:
        r = subprocess.run([exe, "-p", "ok 라고만 답해", "--max-turns", "2", "--model", model_for("simple")], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=180, env=env)
        out = (r.stdout + r.stderr).lower()
        ok = not any(k in out for k in ("not logged in", "please run /login", "invalid api key", "authentication_error",
                                         "oauth token has expired", "401"))
        ok = ok and (r.returncode == 0 or "max turns" in out)
    except Exception:  # noqa: BLE001
        ok = False
    _READY[exe] = ok
    return ok


# 실행기와 함께 배포된 설정을 쓴다. 작업 사본의 오래된 모델 지정이 시장 정책을 덮지 않는다.
MARKET_JOBS = {"market-daily", "market-deep-watch"}


def model_for(task: str, provider: str = "anthropic") -> str:
    import yaml
    cfg = yaml.safe_load((ROOT / "config" / "models.yaml").read_text(encoding="utf-8"))
    tier = cfg["tasks"].get(task, cfg["tasks"]["default"])
    model = cfg["providers"][provider][tier].get("model")
    if not model:
        raise RuntimeError(f"모델 배정 없음: {provider}/{task}")
    return model


MARKET_PRIORITY = """[모델 정책]
- 담당 모델은 {model}이다. 수집은 Sonnet 5.6, 소재 판단·구성·대본 제작·검수는 Opus 5.6 이 맡는다. Fable 은 쓰지 않는다.
- 이 단계 안에서 하위 에이전트(Agent)를 띄울 때도 난이도로 모델을 고른다: 자료 수집·전사·클립 자르기·형식 변환·렌더 확인은 worker(Sonnet 5.6), 근거 판단·번역·대본·화면 검수는 senior(Opus 5.6). 쉬운 일을 상위 모델에 맡기지 않는다.
- 시장 제작에서 D2 및 구성 검수는 대본 작성과 독립된 senior가 맡는다. 실제 판정과 근거를 기록하고 통과 전에는 렌더하지 않는다.
- 최종 종합 검수는 업로드 직전에 한 번 수행한다. 별도 review 단계가 있으면 그 단계에 맡긴다. 일요일 주간 종합처럼 단계 안에서 끝나는 경우에도 같은 검수가 필요하다.
- 원음이 회사 IR 공식 웹캐스트에만 있고 등록이 필요하면 묻지 않고 등록해 원음을 받는다(2026-12-18 사용자 상시 승인). 입력값은 E:/ytflow-local/_local/secrets/webcast-identity.json 의 필수 항목만, 필수 약관만 동의하고 마케팅·선택 동의는 하지 않는다. 비밀번호·결제·인증 코드·CAPTCHA 가 나오면 멈추고 보고한다.
- 검수자의 판정과 사용자 승인을 구분한다. 비공개 업로드 외에 공개·예약·삭제를 하지 않는다.
"""

OPUS_REVIEW_PROMPT = """'이어 읽는 시장' 분석 영상의 **상세 검수 (Opus)** 단계다. 바로 다음 단계가 최종 검수이며 너의 근거 자료를 받는다.
- 일감: 작업 폴더의 이번 영상 프로젝트(DEEP_WATCH.json 또는 오늘 만든 projects/ 폴더). 만든 것이 없으면 그렇게 적고 끝낸다.
- 범위: 대본·자막·장면표·프레임·근거 검수표·sync_qa·layout_qa·풀이 과정 기록(topic_decision·assumptions·script_plan·elements·verification·packaging)을 읽고, 숫자·발언·출처·구성(기승전결)·화면 겹침·자막 싱크를 직접 확인한다. 프레임 추출 외에 렌더를 다시 하지 않는다.
- 금지: 유튜브 업로드·예약·공개, git commit·push, 원격 쓰기, 다른 프로젝트 수정. 프로젝트 파일은 고치지 않고 '고칠 것'으로 적기만 한다.
- 결과: 아래 경로 한 곳에만 한국어 마크다운으로 저장한다 — {handoff}
  구성: ① 확인한 것(파일·프레임·출처, 항목별 ✓/△/✗ + 근거 한 줄) ② 확인하지 않은 것 ③ 고칠 것·보류 사유 ④ Opus 의견(통과/보류).
- 약 150줄 이내. LOCAL_RESULT.md·ROUTINE_STOP 은 만들지 않는다.
"""

FINAL_ADDENDUM = """

[최종 검수 보강 — 위 지시문보다 우선]
- 앞선 Opus 상세 검수 근거 {handoff} 를 먼저 읽고 사용한다. 전체 검수를 처음부터 되풀이하지 않고, 근거가 부족하거나 ✗·△ 인 항목과 판단이 필요한 종합 항목(기승전결·축·모순·사실)만 직접 확인한다.
- 상세 검수자를 또 띄우지 않는다(이미 했다).
- 기존 안전장치 그대로: 비공개 업로드만(예약·공개 금지), 제목·썸네일 A/B/C 는 사용자 통과 대기, 최종 승인은 사용자, 자동 승인 금지.
"""


EARNINGS_UNTIL = "2027-02-20"
EARNINGS_FOCUS = """

[실적 시즌 우선 — 2026-12-17 사용자 지시, 2027-02-20 까지]
- 이번 기간의 심층 주제는 실적 발표와 그 컨퍼런스콜, 기술 행사·CEO 콜(기조연설·투자자 행사)에서 나온 경영진의 원발언을 중심으로 고른다. 미국 기업을 우선하고 국내 단독 주제는 뒤로 둔다.
- 중심 발언은 해당 콜·행사의 공식 녹취나 웹캐스트에서 확인한 구간만 쓴다. 콜이 아직 열리지 않았으면 '지켜봄'으로 두고 콜이 끝난 뒤 첫 회차에 다시 판단한다.
- 실적 숫자는 회사 보도자료·공시와 대조한다. 콜이 끝난 같은 날 원발언과 공시가 모두 확인되면 '만듦' 후보로 올린다.
- 이 우선순위가 근거 기준(1차 자료·독립 검증·여섯 칸 뼈대)을 낮추지 않는다.
- 마이크론 FQ1(12/17 콜) 편은 사용자 대화 세션에서 따로 제작한다. 2026-12-20 까지는 이 주제를 '만듦'으로 올리지 않고 다른 실적 주제를 고른다.
"""


def require_opus_agent(wt: Path) -> None:
    """3-1 관문 대체용 Opus 에이전트(.claude/agents/senior.md)가 없으면 시작하지 않음 (fail closed)."""
    f = wt / ".claude" / "agents" / "senior.md"
    text = f.read_text(encoding="utf-8", errors="replace") if f.exists() else ""
    head = text.split("---")[1] if text.startswith("---") and text.count("---") >= 2 else ""
    if not any(re.fullmatch(r"model:\s*(opus|claude-opus-[\w-]+)", ln.strip().lower()) for ln in head.splitlines()):
        raise RuntimeError("렌더 전 3-1 관문용 Opus 에이전트(.claude/agents/senior.md) 없음 — 시작하지 않음")


def market_steps(job_name: str, steps: list[dict], handoff: Path, *, weekly: bool = False) -> list[dict]:
    """시장 두 작업만: 단계별 모델을 정하고 review 앞에 Opus 상세 검수 단계를 끼운다. 다른 작업은 그대로."""
    if job_name not in MARKET_JOBS:
        return steps
    if weekly and job_name == "market-daily":
        # 주간 종합은 이 단계에서 독립 검수와 비공개 제출을 마친다.
        # 종료 표식이 누락돼도 분석 편 판단이나 업로드를 다시 시작하지 않는다.
        steps = [s for s in steps if s.get("name") == "collect"]
        if len(steps) != 1:
            raise RuntimeError("일요일 주간 종합 단계가 하나여야 합니다")
    out: list[dict] = []
    for st in steps:
        st = dict(st, market_policy=True)
        name = st.get("name", "")
        task = "final_review" if name == "review" else st.get("task", name)
        if weekly and job_name == "market-daily" and name == "collect":
            task = "make"
        st["model"] = model_for(task)
        if name == "judge" and dt.date.today().isoformat() <= EARNINGS_UNTIL:
            st["suffix"] = st.get("suffix", "") + EARNINGS_FOCUS
        if st.get("name") == "review":
            out.append({"name": "review_opus", "inline": OPUS_REVIEW_PROMPT.format(handoff=handoff),
                        "model": model_for("review"), "timeout_min": 60, "market_policy": True})
            st["suffix"] = FINAL_ADDENDUM.format(handoff=handoff)
        out.append(st)
    return out


def step_prompt(st: dict, wt: Path) -> str:
    body = st["inline"] if st.get("inline") else (wt / st["prompt"]).read_text(encoding="utf-8")
    if st.get("market_policy"):
        body = MARKET_PRIORITY.format(model=st.get("model")) + "\n" + body
    return body + st.get("suffix", "")


def agent_cmd(wt: Path, env: dict, run: Run, model: str | None = None, strict: bool = False, task: str = "") -> tuple[list[str], str]:
    exe = find_claude()
    ready = bool(exe and claude_ready(exe, env))
    if strict and not (ready and model):
        raise RuntimeError("시장 작업은 Claude(명시 모델)만 씀 — 로그인 안 됨·모델 없음이면 Codex·API 로 대체하지 않고 멈춤")
    if ready:
        model = model or model_for(task)
        return [exe, "-p", "--permission-mode", "default", "--model", model], f"claude({model})"
    if exe:
        run.log(f"Claude Code 로그인 안 됨 ({exe}) — Codex 로 대신 (docs/56 §1 한 번 로그인)")
    codex = shutil.which("codex")
    if codex:
        cm = model_for(task, "openai")
        return [codex, "exec", "-s", "workspace-write", "-m", cm, "-C", str(wt), "-"], f"codex({cm})"
    return [], ""


PHONE_HOOK_FILE = Path("E:/ytflow-local/_local/secrets/phone-webhook.txt")


def phone_push(title: str, text: str) -> None:
    """휴대폰 알림 (2026-12-20 사용자: Remote Control 없이 자동으로). MacroDroid 웹훅 매크로 'ytflow 작업 알림'이
    ?t=제목&m=내용 을 받아 알림을 띄운다. 주소는 환경변수 YTFLOW_PHONE_WEBHOOK 또는 PHONE_HOOK_FILE 한 줄
    (기기 ID 가 들어 있어 저장소에 넣지 않음). 없거나 실패해도 작업은 계속."""
    url = os.environ.get("YTFLOW_PHONE_WEBHOOK", "").strip()
    if not url and PHONE_HOOK_FILE.is_file():
        url = PHONE_HOOK_FILE.read_text(encoding="utf-8-sig").strip()
    if not url.startswith("https://trigger.macrodroid.com/"):
        return
    import urllib.parse
    import urllib.request
    qs = urllib.parse.urlencode({"t": title[:80], "m": text[:300]})
    try:
        urllib.request.urlopen(f"{url}{'&' if '?' in url else '?'}{qs}", timeout=15).read()
    except Exception as e:  # noqa: BLE001
        print(f"휴대폰 알림 실패: {type(e).__name__}", flush=True)


def notify(title: str, text: str) -> None:
    phone_push(title, text)
    if os.name != "nt":
        return
    q = lambda s: s.replace("'", "''")[:240]   # noqa: E731
    ps = ("Add-Type -AssemblyName System.Windows.Forms; $n=New-Object System.Windows.Forms.NotifyIcon; "
          "$n.Icon=[System.Drawing.SystemIcons]::Information; $n.Visible=$true; "
          f"$n.ShowBalloonTip(15000,'{q(title)}','{q(text)}',[System.Windows.Forms.ToolTipIcon]::Info); Start-Sleep 16; $n.Dispose()")
    subprocess.Popen(["powershell", "-NoProfile", "-WindowStyle", "Hidden", "-Command", ps],
                     creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))


def main() -> None:
    if os.environ.get("CLAUDE_CODE_REMOTE") == "true":
        sys.exit(0)   # 클라우드 세션은 실행하지 않음
    ap = argparse.ArgumentParser()
    ap.add_argument("job", nargs="?")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--list", action="store_true")
    # 시장 회차 이어 가기: make 가 ROUTINE_STOP 으로 멈췄지만 05_edit 인계까지 끝난 회차를 같은 작업 폴더에서
    # make 확인 → 독립 검수 → 최종 검수로. 회차 기록 이름(예: 20261221-205347-856549)을 준다.
    ap.add_argument("--resume", metavar="STAMP")
    a = ap.parse_args()
    if a.list:   # 설치 스크립트가 읽음 — 영문만 (콘솔 인코딩과 무관하게)
        for k, v in load_jobs(ROOT).items():
            print(f"{k}|{v['time']}|{v.get('repeat_hours', '')}")   # 반복 작업(심층 감시)은 시간 간격
        return
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if not a.job:
        ap.error("작업 이름이 필요합니다 (--list 로 목록)")

    if a.job not in load_jobs(ROOT):
        ap.error("등록되지 않은 작업")
    if a.job == "curiosity":
        print("호기심 채널은 사용자 재개 요청 전까지 중지")
        return
    weekly = a.job == "market-daily" and dt.datetime.now().weekday() == 6
    use_bridge = a.job in MARKET_JOBS and not weekly
    if use_bridge:
        sys.path.insert(0, str(ROOT / "scripts"))
        from market_workflow_bridge import Bridge, RepairStructure, pending, with_structure
    if a.dry_run:
        job = load_jobs(ROOT)[a.job]
        steps = job.get("steps") or [{"name": a.job}]
        preview = market_steps(a.job, steps, Path("preview.md"), weekly=weekly)
        for st in (with_structure(preview) if use_bridge else preview):
            print(st["name"], st.get("model") or job.get("model") or model_for(st["name"]))
        return

    run = Run(a.job)
    lock = run.home / "locks" / f"{a.job}.lock"
    lock.parent.mkdir(parents=True, exist_ok=True)
    if lock.exists() and time.time() - lock.stat().st_mtime < 6 * 3600:
        run.log("이미 도는 중 — 이번 차례는 건너뜀")
        return
    # wait_for: 이 작업들이 도는 중이면 이번 차례는 건너뜀 (예: 심층 감시는 아침 브리핑이 렌더하는 동안 PC·목소리 크레딧을 나눠 쓰지 않음)
    for other in (load_jobs(ROOT).get(a.job) or {}).get("wait_for") or []:
        ol = run.home / "locks" / f"{other}.lock"
        if ol.exists() and time.time() - ol.stat().st_mtime < 6 * 3600:
            run.log(f"{other} 가 도는 중 — 이번 차례는 건너뜀")
            return
    guard = None
    if use_bridge:
        from market_workflow_bridge import market_lock
        guard = market_lock(run.home)
        if guard is None:
            run.log("다른 시장 제작 진행 중 · 중복 제작과 더빙을 보류")
            return
    lock.write_text(f"{os.getpid()} {dt.datetime.now():%Y-%m-%d %H:%M}", encoding="utf-8")
    stamp = a.resume or f"{dt.datetime.now():%Y%m%d-%H%M%S-%f}"
    try:
        if a.resume:
            if not use_bridge:
                raise SystemExit("--resume 은 시장 회차만")
            wt, branch = resume_worktree(a.job, a.resume, run.log)
        else:
            wt, branch = market_worktree(a.job, run.log) if a.job in MARKET_JOBS else worktree(a.job)
        jobs = load_jobs(wt)
        if a.job not in jobs:
            raise SystemExit(f"config/local_routines.yaml 에 '{a.job}' 작업이 없습니다")
        job = jobs[a.job]
        # queue: 클라우드 판단이 올린 일감이 있을 때만 에이전트를 띄움 (2026-11-26 — 탐색은 클라우드, 제작만 PC)
        if a.job in MARKET_JOBS and not job.get("queue"):
            run.log("자체 자료 수집 · 외부 대기열 미사용")
        if job.get("queue") and not a.resume:
            q = sorted(p for p in (wt / job["queue"]).glob("*.json"))
            if use_bridge:
                queued = len(q)
                q = pending(run.home, q, run.log)
                run.log(f"심층 대기열 {queued}건 · 제출 확인 또는 확인 대기 제외 후 {len(q)}건")
            if not q:
                run.log("대기 일감 없음 — 이번 차례는 건너뜀")
                return
        if job.get("queue") and not use_bridge:
            import json
            item = json.loads(q[0].read_text(encoding="utf-8"))
            item["queue_file"] = q[0].relative_to(wt).as_posix()
            (wt / "DEEP_WATCH.json").write_text(json.dumps(item, ensure_ascii=False, indent=1), encoding="utf-8")
            run.log(f"일감 집음: {item['queue_file']} (남은 일감 {len(q) - 1}개)")
        tmp_base = WORK / "tmp"
        tmp_base.mkdir(parents=True, exist_ok=True)
        tmp = Path(tempfile.mkdtemp(prefix=f"{a.job}-", dir=tmp_base))
        env = dict(os.environ, TEMP=str(tmp), TMP=str(tmp), PYTHONUTF8="1", PYTHONIOENCODING="utf-8",
                   YTFLOW_LOCAL_ROUTINE=a.job,
                   # 하위 에이전트를 백그라운드로 돌려도 claude -p 가 10분 뒤 끊지 않게 (11-23 AI 커닝 편 조사 중단)
                   CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS="0")
        # 단계: steps 가 있으면 차례로 (단계마다 지시문·모델·시간), 없으면 prompt 하나.
        # 어느 단계든 작업 폴더에 ROUTINE_STOP 을 만들면 거기서 끝 (예: 판단 단계가 '안 만듦').
        steps = job.get("steps") or [{"name": a.job, "prompt": job["prompt"], "timeout_min": job.get("timeout_min", 180)}]
        handoff = run.home / "handoff" / f"{stamp}-{a.job}-opus-review.md"
        bridge = Bridge(wt, run.home, stamp, a.job, resume=bool(a.resume)) if use_bridge else None
        if bridge:
            if job.get("queue") and not a.resume:
                bridge.enqueue(q)
                run.log(f"심층 대기열 {len(q)}건 · 구성 검수에서 시장 소재 우선순위 대조")
            handoff = bridge.handoff
            run.log(f"시장 구성·비공개 검수 기록 {bridge.base}")
        steps = market_steps(a.job, steps, handoff, weekly=weekly)
        if bridge:
            steps = with_structure(steps)
        strict = a.job in MARKET_JOBS
        if strict:
            require_opus_agent(wt)
            for k in ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN"):   # 값은 읽지 않고 제거만 — 구독 로그인만 쓰게
                env.pop(k, None)
            env["YTFLOW_LLM_BACKEND"] = "claude-cli"
            handoff.parent.mkdir(parents=True, exist_ok=True)
        stop_f = wt / "ROUTINE_STOP"
        results, outs, who, rc, t0, stopped_at = [], [], "", 0, time.time(), None
        if a.resume:
            names = [st.get("name") for st in steps]
            if "make" not in names:
                raise SystemExit("이어 갈 make 단계가 없는 작업")
            bridge.restore()
            bridge.after("make", env, "", results)   # 인계물·전망 대조·랩 증명을 다시 확인 (안 맞으면 여기서 멈춤)
            run.log(f"이어 가기 · make 인계 확인 통과 · {bridge.slug}")
            steps = steps[names.index("make") + 1:]
        for i, st in enumerate(steps):
            prompt = COMMON.format(title=job.get("title", a.job), wt=wt, branch=branch, root=ROOT,
                                   today=f"{dt.datetime.now():%Y-%m-%d (%a) %H:%M}", prompt=st.get("prompt") or f"러너 내장 ({st.get('name')})") + \
                step_prompt(st, wt)
            cmd, who = agent_cmd(wt, env, run, st.get("model") or (None if strict else job.get("model")), strict,
                                 task=st.get("task") or st.get("name", ""))
            if not cmd:
                raise SystemExit("claude·codex 둘 다 실행할 수 없음 — docs/56 §1")
            allowed = (load_jobs(ROOT).get(a.job) or {}).get("allowed_tools")   # 작업 폴더(원격) 설정이 아니라 실행기 설정에서만
            if not bridge and allowed and who.startswith("claude"):
                # 2026-12-20: 시장 밖 작업(채널 운영 등)도 필요한 명령만 허용 목록으로 (시장은 bridge 가 따로 넣음)
                from market_workflow_bridge import permit
                cmd = permit(cmd, [str(r) for r in allowed])
            if bridge:
                prompt, cmd = bridge.prepare(st["name"], prompt, cmd)
            elif strict:   # 일요일 주간 종합도 랩 실행기로 만든다 — 계약·블록 문서를 읽을 수 있게
                lab = Path(os.environ.get("YTFLOW_LAB", "E:/CodexWork/video-workflow-lab-episode"))
                if lab.is_dir():
                    cmd[1:1] = ["--add-dir", str(lab)]
            run.log(f"시작: {a.job}/{st.get('name', i)} ({who}) · 작업 폴더 {wt}")
            try:
                r = subprocess.run(cmd, cwd=wt, input=prompt, text=True, encoding="utf-8", errors="replace",
                                   capture_output=True, timeout=int(st.get("timeout_min", 180)) * 60,
                                   env=dict(env, YTFLOW_HOLD_PUBLISH="1") if bridge else env)
                rc, out = r.returncode, (r.stdout or "") + "\n--- stderr ---\n" + (r.stderr or "")
            except subprocess.TimeoutExpired as e:
                rc, out = 124, f"시간 초과 ({st.get('timeout_min')}분)\n{e.stdout or ''}"
            outs.append(f"===== {st.get('name', i)} ({who}) 종료 코드 {rc} =====\n{out}")
            stage_result = ""
            res_f = wt / "LOCAL_RESULT.md"
            if res_f.exists():
                stage_result = res_f.read_text(encoding="utf-8-sig").rstrip()
                results.append(stage_result)
                res_f.unlink()
            if strict and st.get("name") == "review_opus" and not rc and \
                    (not handoff.exists() or not handoff.read_text(encoding="utf-8", errors="replace").strip()):
                rc = 3   # 인계 파일 없음 — 최종 검수 단계로 넘어가지 않음 (fail closed)
                outs.append("Opus 상세 검수 인계 파일 없음 — 최종 검수·업로드 단계로 가지 않음")
            reason = ""
            if bridge:
                if not rc and not stop_f.exists() and st["name"] in ("collect", "judge"):
                    marker = wt / ("DEEP_SCAN.md" if st["name"] == "collect" else "DEEP_WATCH.json")
                    if not marker.is_file() or not marker.read_text(encoding="utf-8-sig").strip():
                        rc, reason = 3, f"인계 파일 {marker.name} 누락"
                if stop_f.exists() or rc:
                    bridge.log("stop", stage=st["name"], rc=rc)
                else:
                    try:
                        bridge.after(st["name"], env, stage_result, results)
                        if st["name"] == "structure":
                            run.log(f"시장 주제 검수 통과 · {bridge.slug} · {bridge.base}")
                    except Exception as exc:
                        if isinstance(exc, RepairStructure) and not bridge.repair:
                            bridge.retry_structure(str(exc))
                            run.log(f"구성 보완 1회 · {exc} · 기존 발언·원자료 대조 후 재검수")
                            steps.insert(i + 1, dict(st))
                            continue
                        rc = 3
                        bridge.log("hold", stage=st["name"], error=type(exc).__name__)
                        reason = str(exc).splitlines()[0][:320] if str(exc) else type(exc).__name__
                if rc or stop_f.exists():
                    if stop_f.is_file() and not reason:
                        reason = stop_f.read_text(encoding="utf-8-sig", errors="replace").strip()
                    if not reason and st["name"] == "review_opus" and not handoff.exists():
                        reason = "독립 검수 인계 누락"
                    detail = reason or stage_result.strip() or ("실행 시간 초과" if rc == 124 else f"단계 종료 코드 {rc}")
                    status = "실패" if rc else "중단"
                    results.insert(0, f"{a.job} {st['name']} {status} · {detail.splitlines()[0][:320]}")
                else:
                    run.log(f"통과 {st['name']} · {bridge.slug or '시장 후보 준비'}")
            if stop_f.exists() or rc:
                stopped_at = i
                break
        mins = (time.time() - t0) / 60
        res = "\n\n".join(results) or f"{a.job}: 보고 없음 (종료 코드 {rc}) — 로그 확인"
        first = res.strip().splitlines()[0] if res.strip() else a.job
        qs = job.get("quiet_skip")
        quiet = [steps[0].get("name")] if qs is True else (qs or [])
        if stopped_at is not None and not rc and steps[stopped_at].get("name") in quiet:
            # 훑기·판단 단계에서 멈춤(새 소재 없음·안 만듦) — 2시간마다 알림·보고 파일을 쌓지 않고 로그 한 줄만
            run.log(f"끝: {first} ({mins:.0f}분)")
            (run.home / "logs" / f"{a.job}.last.txt").write_text("\n\n".join(outs), encoding="utf-8")
            return
        rep = run.home / "reports" / f"{stamp}-{a.job}.md"
        rep.parent.mkdir(parents=True, exist_ok=True)
        rep.write_text(res.rstrip() + f"\n\n---\n에이전트 {who} · 종료 코드 {rc} · {mins:.0f}분\n"
                       + f"로컬 작업 폴더 {wt}\n", encoding="utf-8")
        (run.home / "logs" / f"{stamp}-{a.job}.agent.txt").write_text("\n\n".join(outs), encoding="utf-8")
        run.log(f"끝: {first} (종료 코드 {rc}, {mins:.0f}분) · 보고 {rep}")
        notify(job.get("title", a.job), first)
        if bridge and rc:
            raise SystemExit(rc)
    except Exception as e:  # noqa: BLE001
        run.log(f"오류: {e}")
        notify(f"ytflow {a.job} 실패", str(e))
        raise
    finally:
        lock.unlink(missing_ok=True)
        if guard is not None:
            guard.close()


if __name__ == "__main__":
    main()
