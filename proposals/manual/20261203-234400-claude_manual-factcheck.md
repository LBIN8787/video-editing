---
kind: rule
project: null
from_branch: claude/manual-factcheck
date: 20261203-234400
source: claude/ai-infra-bottleneck
status: new
---
2026-12-03 사용자 원문: '앞으로 팩트체크를 더 철저히하세요 메뉴얼과 스킬 템플릿에 추가하세요' — 계기: AI 병목 편에서 쓴 세션이 '광통신 분기~1년'을 통과시켰고 새 세션 검수에서 ❌(1~2년)+⚠️10. 반영할 것(패치 완성본 proposals/manual/patches/20261203-factcheck-4-2.patch, git apply): (1) manual/13-script.md §4-2 독립 팩트체크 — 쓴 세션과 다른 새 세션이 D2 직전·D4 직전, 결론을 받치는 숫자부터, 속도≠시점, 같은 발표 안 반대 문장, 단서·주어·단위, 2차→1차 승격, 본인 말, 날짜 기준 하나, 판정+고칠 문장 (2) §7 7-1 자체 검사 (3) 새 스킬 skills/script-factcheck + video-script 규칙 한 줄 (4) 템플릿 manual/templates/factcheck.md. 반영 뒤 sync_skills·manual-bump.
