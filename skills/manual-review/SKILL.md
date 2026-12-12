---
name: manual-review
description: 매뉴얼 정기 검토(매일 밤 자동 실행·사람이 "매뉴얼 검토해" 할 때). 한 장짜리 manual/README.md 를 기준으로 manual-audit 로 충돌·과적합·폐지된 기준 잔재·깨진 참조를 재고, 판단이 필요 없는 것만 고쳐 커밋하고, 판단이 필요한 것은 질문으로 남겨 그래프·알림으로 알린다. 되풀이된 피드백만 새 규칙으로 올린다.
---

# 매뉴얼 정기 검토

> 2026-12-04 사용자: "자주 피드백한 내용들만 정리해서 메뉴얼과 스킬로 확 압축하세요". 그래서 효력 있는 매뉴얼은 **`manual/README.md` 한 장**뿐입니다. 옛 19개 문서는 스냅샷 브랜치 `manual/vN` 에만 있고 효력이 없습니다. 이 검토의 목표는 **README 를 짧게 유지하는 것**입니다 — 규칙을 늘리는 일보다 줄이는 일이 먼저입니다.

## 순서
0. **잠금:** `python -m ytflow manual-lock acquire --purpose "정기 검토 YYYY-MM-DD"`. 다른 세션이 잡고 있으면 `manual-lock request "정기 검토 YYYY-MM-DD"` 를 남기고 보고서만 읽어 알림으로 보고하고 끝냅니다.
1. **최신으로:** `git fetch origin` → `git merge origin/main`. 충돌은 양쪽 내용을 살려 풀고, 내용이 서로 반대면 그 줄은 그대로 두고 물어볼 것으로 남깁니다. 원격 `manual/vN` 스냅샷 브랜치는 그대로 둡니다(완료 조건: 푸시한 브랜치가 작업 브랜치·main 뿐).
2. **README 를 처음부터 끝까지 읽습니다.** 그다음 `python -m ytflow manual-graph` → `python -m ytflow manual-audit` → `manual/audit.md`.
3. **과적합 점검 (매일):** README 의 각 줄에 대해
   - 한 편·한 주제·한 채널의 반응인데 공통 규칙처럼 적혔나 → 그 채널·템플릿으로 내리거나 지울 것으로 남김.
   - 숫자 상한·하한(몇 %, 몇 초, 몇 명, 몇 분)으로 적혔나 → 목적과 넘치거나 모자랄 때 무엇이 무너지는지로 고쳐 씀(뜻이 같을 때만 바로 고침).
   - 확인하는 쪽이 문장뿐인가 → `skills/video-done` 의 같은 줄에 끝났을 때 보이는 상태와 확인하는 쪽(검사·Opus·Fable)이 적혀 있는지 확인.
4. **모순 점검:** 장부 `manual/contradictions.yaml`.
   - 매일: 지난 검토 뒤 바뀐 지침(`git diff <장부 last_commit>..HEAD`)을 README 와 맞댑니다. 대상: README, `manual/templates/market-analysis.md`, AGENTS.md, `skills/*/SKILL.md`, `prompts/`, `styles/*/STYLE.md`·recipes, `channels/*/channel.yaml`, 검사 코드(`ytflow/stages/checklist.py`).
   - **README 와 반대되는 옛 해석이 어디에든 다시 나타나면** 그것은 판단할 것 없이 낡은 쪽입니다 → 바로 고침. 예: MC 인사 오프닝, 카메라 계속 움직임, 롱폼 10분 MUST, 스타일 40% 이하, 해요체, 인사이트 4명 이상, 자동 예약 공개, 매일 시장 브리핑 영상, 큰 숫자 카운트, 두 사람 분할 썸네일.
   - 7일마다(audit 에 `전체 모순 점검 차례`): 스킬·프롬프트·스타일 문서 전체를 README 와 맞댑니다. 옛 매뉴얼 버전·절 번호·문서 번호를 가리키는 문장은 README 의 규칙 이름으로 바꾸거나, README 에 같은 내용이 없으면 그 규칙은 일부러 지운 것이므로 지웁니다(완료 조건: `python scripts/pin_check.py` 0건). `list_triggers` 로 정기 작업 지시문도 읽어 README 와 맞대고(장부에 `file: "schedule:<작업 이름>"`), 낡은 쪽이 분명할 때만 `update_trigger` 로 고쳐 알림에 적습니다.
   - 권위 순서: 날짜 있는 사용자 원문 > README > 시장 템플릿 > AGENTS > skills·prompts·styles·channels > docs(효력 없음). 낡은 쪽이 분명하면 고치고 `status: resolved`, 둘 다 그럴듯하면 `status: open`(물어볼 것).
   - 끝나면 `python -m ytflow manual-audit --checked` (전체면 `--checked --full`).
5. **새 규칙 올리기 — 아주 좁게:** `manual/feedback.yaml` 의 새 피드백 가운데
   - **같은 지적이 서로 다른 2일 이상** 나왔거나, 사용자가 **"앞으로·항상·고정"** 이라고 한 것만 README 에 한 줄로 올립니다. 사실·권리·안전·승인 원칙은 한 번이라도 남깁니다.
   - 한 줄에는 지킬 것 + 이유(넘치거나 모자라면 무엇이 무너지나) + `— N일 · 확인:` 을 적습니다. 같은 줄을 끝났을 때 보이는 상태로 바꿔 `skills/video-done` 에도 더합니다.
   - 한 번만 나온 반응은 `feedback.yaml` 에 기록으로만 둡니다(완료 조건: 그 반응이 README 에 새 줄로 생기지 않고 `feedback.yaml` 에 있음). 이미 있는 줄과 같은 뜻이면 날짜 수만 고칩니다.
   - 규칙의 뜻을 바꾸거나 새 줄을 더했으면 `python -m ytflow manual-bump "요약"`. 뜻이 같은 정리(참조·표기)만 했으면 `manual/VERSION` 을 그대로 둡니다.
6. **고치는 것 / 묻는 것:**
   | 종류 | 처리 |
   |---|---|
   | 옛 해석의 잔재, 깨진 참조(지운 문서), 옛 그래프 | 바로 고침 |
   | 같은 뜻의 숫자 표현 → 목적 표현 | 바로 고침 |
   | 규칙의 층·MUST 여부, 범위가 애매한 줄, 반대되는 두 사용자 원문 | 묻기만 함 |
   | 다른 에이전트의 제안(`proposals/manual/`) | 피드백·리뷰는 그 명령으로 원문 그대로 옮기고, 규칙 변경 제안은 물어볼 것으로 |
   | 새 모델이 `config/models.yaml` 보다 새로 보임 | 물어볼 것으로 |
   사용자 원문 인용(`>`)·reviews·feedback 은 글자 그대로 둡니다(완료 조건: `git diff` 에 그 줄의 변경이 0). 같은 질문이 며칠째면 '며칠째'만 적습니다.
7. **마무리:**
   - `python -m ytflow manual-audit --note "정기 검토" --fixed "고친 것 한 줄" …`
   - `python -m ytflow manual-graph --artifact <스크래치>/manual-graph.html` → Artifact 도구로 같은 공유 페이지(`ytflow/stages/manualgraph.py` 의 `ARTIFACT_URL`)에 다시 올립니다.
   - 커밋·푸시(`정기 검토 YYYY-MM-DD: 고친 것 N · 물어볼 것 M`) → main 으로 PR 을 만들어 합칩니다(2026-11-15 허락). 충돌이면 합치지 말고 보고.
   - `python -m ytflow manual-lock release`.
8. **알림:** `매뉴얼 검토 MM/DD — 고친 것 N · 물어볼 것 M · 열린 모순 K` + 물어볼 것 첫 1~2개. 없으면 "깨끗함".

## 이 검토의 범위 (완료 조건)
- 새 규칙은 되풀이된 피드백으로만 만듭니다 — README 의 새 줄마다 서로 다른 2일 이상이거나 '앞으로·항상·고정' 원문이 있음(사실·권리·안전·승인 원칙은 위 5번처럼 한 번이라도).
- README 에는 지금 효력 있는 규칙만 둡니다 — 옛 매뉴얼에서 옮겨 온 줄이 0.
- 사용자 원문은 글자 그대로 둡니다.
- 이 검토는 문서만 다룹니다 — 영상 렌더·업로드 명령을 돌린 기록이 0.
- 애매한 것은 물어볼 것으로 남깁니다 — 알림의 '물어볼 것'에 그 줄이 있음.
