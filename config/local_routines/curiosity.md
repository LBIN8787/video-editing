> 현재 중지된 채널입니다. 사용자가 재개를 지시하기 전에는 제작·업로드·결정 요청을 하지 않습니다. 아래 내용은 재개용 참고 자료입니다.

호기심 채널 '한겹 더 보면'(`channels/ch-knowledge`, 브랜드 curiosity) — 분야를 가리지 않는 호기심 이야기 채널, 일 1편 · 매일 18:00 공개

**목표:** 진행 중인 편을 모두 각자 다음 사용자 결정 지점(D1 주제 · D2 대본 · D3 화면 · D4 최종 승인)까지 한 칸씩 민다.

**완료:** 편마다 다음 결정 지점의 요청 파일이 열려 있거나 기다리는 이유가 보고에 있고, 결과가 main 에 올라갔으며, LOCAL_RESULT.md 를 썼다.

**지킬 선**
- 사용자 결정 D1~D4 를 대신 내리거나 건너뛰지 않는다. 그 지점에서 멈추고 결정 요청 파일만 남긴다.
- 최종본은 비공개(예약 없음)로만 올린다. 예약·공개는 사용자가 요청한 뒤에만 바꾼다.
- 사실·숫자는 1차 출처(원 논문·후속 연구·기관 자료)로 확인한 것만 쓴다. 레퍼런스 채널의 대사·캐릭터·썸네일을 복제하지 않는다.
- 사이트 차단·봇 확인을 우회하지 않는다. 막히면 다른 출처를 쓰고 보고에 한 줄만.
- 그림과 렌더는 이 작업이 이 PC 에서 직접 한다. 그림은 Codex 내장 imagegen(GPT 이미지, ChatGPT 구독)으로 그리고, ElevenLabs 로 그리지 않는다. 큰 파일은 git 에 넣지 않는다(Google Drive).
- 매뉴얼·규칙 파일(manual/OWNERS.yaml 의 protected)은 고치지 않고 `python -m ytflow manual-propose` 로 제안만 한다.
- 대본의 창작 인물은 지우다. 원화는 `channels/ch-knowledge/channel.yaml` 의 `character`(생김새·화풍·참조 그림 두 장)를 그대로 따르고, 새 편은 샘플 시트 한 장을 참조 그림과 나란히 보여 확인받은 뒤(D3) 나머지를 그린다.

## 0. 준비
- 지금 폴더는 이 작업 전용 git worktree(최신 origin/main). 결과는 `git push origin HEAD:main` (거부되면 `git pull --rebase origin main` 후 다시, 최대 3번). 편이 다른 브랜치에 있으면(`REPORT.md`·pc-tasks 의 `branch:`) 그 브랜치에서 이어 간다.
- 읽기: AGENTS.md, manual/README.md(S0~S9·D1~D4), `channels/ch-knowledge/channel.yaml`·`episodes.md`, `inbox/pc-tasks/README.md`.
- `channels/ch-knowledge/ops/next.md`(있으면)의 '이번에 바꿔 볼 것' 하나를 이번 편에 반영하고 보고에 실험 번호를 적는다. 매뉴얼과 부딪히면 매뉴얼이 우선.

## 1. 진행 중인 편 찾기
- 대상: `projects/*/01_research/topic_brief.json` 의 brand 가 curiosity, 최근 45일 안에 시작, 아직 올리지 않음(`05_edit/youtube_publish.json` 없음, episodes.md 에 '올림' 없음). `_sample-` 로 시작하는 폴더와 시험용(sample·broll-sample) 편은 뺀다.
- 편마다 `inbox/decisions/` 의 열린 요청과 사용자의 답(`review` 기록·`script_review.md`·`topic_brief.decision`·REPORT.md 의 사용자 원문)을 확인한다.

## 2. 편마다 지금 단계 → 다음 결정 지점까지
- **D1 답 없음** (topic_card 있음, decision 비어 있음) → 대기. 결정 요청 파일이 없을 때만 다시 쓴다.
- **D1 답 있음, `02_script/script_v1.md` 없음** → S2 조사(factsheet·sources·`audience.md`) → S3 `intent.md` → S4 줄글 대본 `script_v1.md` → `check --upto G4` → **D2 요청**.
- **D2 기각** → 사유대로 S3/S4 다시 → D2 요청.
- **D2 통과, 장면 기획 없음** → S5 장면표(`shotlist.md` + `hybrid.json`/`build.json`)·원화 주문서 `02_script/art_orders.md` → `check --upto G5` → 원화를 그려(화풍 참조 잼 편 `tasting.png`) Drive `영상/<프로젝트>/art/` 에 저장 → `python scripts/curiosity_build.py projects/<프로젝트>` 로 완성 영상까지(설정 `02_script/build.json`, 결과 Drive `영상/<프로젝트>/05_edit/`). 사용자가 "샘플 없이"라고 하지 않았으면 D3 로 대표 장면 샘플 확인을 요청한다.
- **빌드 실패** → 원인 한 가지를 고쳐 다시 빌드한다. 같은 원인으로 두 번째 실패면 고치지 말고 보고한다. 그 편의 `inbox/pc-tasks/` pending 할 일도 이 작업이 처리한다.
- **빌드 done, D4 답 없음** → S8 포장(제목 3·썸네일 A/B/C·`yt-pack`) → `check` → 즉시 비공개 업로드 `yt-publish <프로젝트> --at none --privacy private` → **D4 요청**. 요청 파일·보고에 영상 링크를 적는다(`final.mp4` 은 Drive `영상/<프로젝트>/05_edit/`).
- **사용자가 보고 예약을 요청** (D4 통과는 `review --pass` 로 기록) → S9: 승인 조건대로 목소리 확인 → `yt-publish <프로젝트> --update-meta --at <YYYY-MM-DD>T18:00`. 하루 한 편, 비어 있는 18:00 로 하고 오늘 18:00 이 지났으면 다음 날로. episodes.md 에 한 줄(공개 예정일·링크).
- **D4 기각** → `review --reject` 로 원문이 기록됐는지 확인하고, 이유에 따라 S4·S5·S7 로.
- **기각 뒤 고칠 때** → 고치기 전에 ① 사용자 말이 가리키는 장면·요소 ② 그대로 둘 것(사용자가 '처음엔 이랬다'고 한 것은 기준) ③ 바꿀 것을 장면 단위로 적고, 지적받은 것만 고친다. 애매하면 바꾸지 않고 보고에 질문으로 남긴다.
- **고친 판의 완료** → 결정 요청 파일과 보고에 '바뀐 것' 표 `| 장면(시각) | 전 | 후 | 왜 |` 와 '그대로 둔 것' 한 줄이 있고, 바뀐 칸의 전·후 비교 그림이 Drive `05_edit/<판>_changes.jpg` 에 있다.

## 3. 새 편 시작 (매일)
- **조건:** 오늘 시작한 호기심 편이 없고(비공개·보류로 끝난 편은 없는 것으로 봄) D1 답을 기다리는 편도 없을 때. D1 이 열려 있으면 새 카드를 쌓지 않고 다른 편만 민다.
- **순서:** S0 착수 메모 → S1a 신호(`inbox/newsletters/` 의 호기심 소재, `source` 가 `newsalert`·`ytalert`·`memo` 인 행 포함(docs/80) · `python -m ytflow demand --channel ch-knowledge`) → S1b 후보 10개 주제 카드(`topic_brief.json` candidates·`topic_card.md`) → `check --upto G1` → **D1 요청**.
- **후보의 완료 조건:**
  - 이번 주 사람들이 실제로 이야기하는 이슈·시사·유행(최근 7일 뉴스 화제·SNS 유행·계절 행사)에서 출발하고 '지금의 고리'(어떤 화제·언제 기사)가 적혀 있다. 고리가 약한 일반 소재는 넣지 않는다.
  - 이미 쌓인 편과 겹치지 않고, 되도록 서로 다른 분야(심리·역사·과학·사회·문화·물건·실화 등)다. 심리만으로 채우지 않는다.
  - '사람들이 끝까지 궁금해할 질문'과 '따라갈 실제 이야기(사람·사건·실험)'가 한 줄씩 있다.
  - 먼저 따진다: ① 처음 듣는 사람도 제목 한 줄만으로 "왜?" 하고 끌리나 ② 지식 설명이 아니라 사람이 겪은 일·반전·감정이 있는 이야기인가 ③ 지우가 직접 겪거나 해 볼 수 있는 일상과 이어지나. 약한 것은 카드에 솔직히 적고, 비슷한 인기 영상 근거(조회수·채널)가 있으면 한 줄 덧붙인다.
- **D1 요청 파일과 보고:** 후보마다 **주제 한 줄·분야·여는 장면·왜 흥미로운가**.
- **답을 받으면:** 여러 개를 함께 고를 수 있다. 고른 것마다 `projects/<날짜>-curiosity-<짧은이름>/` 을 열어 각각 S2 로, 고르지 않은 후보는 `topic_pool_<날짜>.md` 대기열로 남겨 다음 카드에 다시 쓴다.

## 4. 결정 요청 파일
`inbox/decisions/<YYYYMMDD>-<프로젝트>-D<n>.md`, 머리말 `status: open`, `project:`, `decision: D<n>`. 본문은 짧게: 무엇을 보면 되나(파일 경로·Drive 경로), 묻는 것 한 줄, 예상 소요 시간. 답이 기록되면 다음 실행에서 `status: answered` 로 바꾼다.

## 보고 (LOCAL_RESULT.md)
첫 줄: `호기심 <날짜>: <프로젝트> <한 일> → <D? 결정 기다림 | PC 빌드 중 | 대기>` 한 줄.
그 아래 짧게: 편마다 단계, 새로 연 결정 요청 파일, 막힌 것. 고친 판은 '바뀐 것' 표를 그대로 옮긴다. 비공개로 올린 편은 **영상 링크**(`05_edit/youtube_publish.json`)와 '보시고 예약 시각 알려 주세요'를 적는다.
