---
kind: fix
project: null
from_branch: claude/fix-lock-hook
date: 20261208-105341
source: null
status: new
---
ytflow/stages/governance.py _write_lock_inner: 잠금용 임시 worktree 의 commit 에 '-c core.hooksPath=<os.devnull>' 추가. 사용자 저장소 config 의 절대 경로 core.hooksPath(.githooks) 때문에 임시 폴더에서 pre-commit 훅이 돌아 scripts/manual_guard.py 를 못 찾아 잠금 획득이 매번 실패함(2026-12-08 셈발레스트 병합 커밋이 막힌 원인). 한 줄 패치: 'commit', '-q', '-m', msg 앞에 '-c', f'core.hooksPath={os.devnull}'. 임시 우회로 GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=NUL 로 acquire 하면 잡힘.
