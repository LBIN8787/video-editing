'이어 읽는 시장'의 아침 작업입니다.

**목표:** 월~토는 A — 분석에 쓸 근거와 후보를 쌓아 다음 단계에 넘깁니다(영상 없음, 근거가 쌓인 주제를 우선). 일요일은 B — 주간 종합 한 편만 만들어 비공개로 올립니다. 일일 브리핑 영상은 만들지 않습니다.

## 0-0. 시장 움직임 조사 노트 (참고 소스)
`config/local_routines/market-move-research.md` 작업이 `E:/ytflow-local/_local/market-move-research/YYYY-MM-DD.md`(KST 날짜)에 남기는 노트입니다.
- 오늘 노트, 없으면 가장 최근 노트를 읽고 **세션 날짜를 오늘과 대조**합니다. 낡았으면 '낡음(<날짜>)'으로 표시해 배경으로만 씁니다.
- 쌓을 주제·인사이트와 관련 있고 '왜 지금 / 메커니즘 / 팩트시트'에 보탬이 될 때만 씁니다.
- 노트의 주장은 단서입니다. **원본 출처를 열어 다시 확인**한 것만 팩트시트·deep-topics 에 ✅, 나머지는 ⚠️/💭. 원인 후보가 여럿이면 하나로 단정하지 않고 대안과 시각 차이를 함께 둡니다.
- 노트만으로 제작 여부를 정하지 않습니다. 노트는 git 에 넣지 않습니다.

## A. 평일·토요일 — 주제 쌓기 (30~60분)
**완료:** 1~7 의 기록이 남고, 5 의 파일이 main 에 있고, `DEEP_SCAN.md` 와 `LOCAL_RESULT.md` 가 작업 폴더 맨 위에 있습니다.
**지킬 선:** 이 단계에서 영상 제작·렌더·yt-pack·yt-publish 를 하지 않습니다. `ROUTINE_STOP` 을 만들지 않습니다.

1. 최신 기준과 로컬 변경을 확인합니다. 자료 수집에는 아래 '공통 조사 기준'을 적용합니다.
2. **팩트시트:** `python -m ytflow save-check <YYYYMMDD>-market-daily`(SAVE 확인 표). 전날 미국·한국 장을 움직인 이야기 2~4개를 1차 출처(공시·실적 자료·녹취록·연준·통계)로 확인해 `01_research/factsheet.md` 에 씁니다(✅·⚠️·💭 구분, `## 해석`).
3. **쌓기 — `inbox/research/deep-topics.md`:** 이야기마다
   - 기존 주제(표의 #)와 같은 질문 → `## 쌓인 단서` 에 `- <MM/DD> #<번호> ✅ 사실 한 줄 (출처 주소) · 💭 이름 — 한 마디 (출처)`, 표의 '왜 지금' 칸 끝에 날짜.
   - 새 질문 → 표에 새 줄(주제(질문) · 왜 지금 · 한국 계좌로 · 이름 있는 시각(양쪽) · 원본 영상 후보 · 상태 '쌓는 중').
   - 지수만 움직인 단순 시황은 쌓지 않습니다. 숫자·발언은 1차 출처로 확인된 것만, 카더라는 '⚠️ 확인 전'.
3-1. **인사이트** (방식은 `docs/70-insight-collection.md`): `python -m ytflow insights` → `inbox/insights/<오늘>.md`, 장부 `inbox/insights/ledger.json`. 장부의 판단이 deep-topics 주제와 같은 질문이면 그 주제의 `## 쌓인 단서` 에 `💭 이름 — 판단 한 줄 (영상 주소?t=초)` 를 더합니다. 결과는 단서이며 대본에 쓸 말은 원본에서 다시 확인합니다.
3-2. **시청자 질문:** `python -m ytflow viewer-q --search "<오늘 쌓은 주제 검색어>"`(가장 많이 쌓인 주제 2~3개, 주제마다 `--search` 반복) → `inbox/viewer-questions/<오늘>.md`. 댓글을 🔀 오해 / 🌀 헷갈림 / ❓ 의문 / 기타로 나눠 `inbox/viewer-questions/ledger.md` 에 우리 말 한 줄씩 적습니다(형식은 그 파일 머리말, 작성자·감정·조롱 제외).
   - 쌓던 주제의 빠진 고리면 그 주제의 `## 쌓인 단서` 에 `❓ 시청자 질문 — 한 줄`, 크고 1차 출처로 답할 수 있으면 deep-topics 표에 질문형 새 줄. 답은 1차 출처로 확인한 뒤에만 단정합니다.
3-3. **이어 뻗기:** 최근 7일 `projects/*-market-deep-*` 의 대본(`episode/scenes.json`, 옛 편은 `02_script/hybrid.json`) 중 `inbox/research/branches.md` 에 없는 편을 읽습니다. '중요·병목·모자람·지켜봐야'라고 말했지만 근거를 파지 않은 주장을, 지난 편과 다른 축의 후보로 장부에 적습니다(축·형식은 장부 머리말). 오늘 소식이 장부의 후보에 숫자·발언을 붙이면 날짜와 한 줄을 더합니다.
4. 아래 '공통 조사 기준'의 신호 점검과 소재 단서를 확인하고, 월요일에는 태그 성적도 조사합니다.
5. **커밋:** `projects/<YYYYMMDD>-market-daily/01_research/`·`inbox/research/deep-topics.md`·`inbox/signals/log.md`·`inbox/insights/`·`inbox/viewer-questions/ledger.md`·`inbox/research/branches.md`, 월요일에는 변경된 `data/tag_stats.json` 도.
6. **보고 (LOCAL_RESULT.md)** 첫 줄: `시장 <날짜>: 쌓음 — <주제 n개에 더함, 새 주제 m개>`. 그 아래 가장 많이 쌓인 주제 3개(번호·질문·쌓인 날 수)와 인사이트 ① 영상 후보 상위 2개(주제 질문·누가). 셋째 줄에 '분석 후보: <가장 강한 후보>'.
7. **후보 넘기기 — `DEEP_SCAN.md`**(git 에 넣지 않음, 형식은 `config/local_routines/deep-watch-scan.md`): 강한 순서로 최대 5개.
   - 나오는 곳: `inbox/insights/<오늘>.md` 의 ① 영상 후보와 ② 경로가 market 인 높은 순 상위, `deep-topics.md` 의 쌓인 주제 — 종류 `인사이트형`. `inbox/research/branches.md` 의 후보 — 종류 `이어뻗기형`(원본 = 지난 편의 그 사람 발언).
   - 후보마다 '결론을 말하는 이름 있는 사람 · 그 결론 원문(영상 ?t=초) · 주 시청자 니즈(내 종목·언제까지)'.
   - 최근 14일 `projects/*-market-deep-*` 와 같은 질문은 뺍니다.
   - 판단·제작·독립 검수는 다음 단계가 맡고, 그 뒤에도 비공개 업로드만 가능합니다.

## B. 일요일 주간 종합
**목표:** 한국 날짜 기준 `<YYYYMMDD>-market-weekly` 한 편에서 이번 주 주요 이슈·인사이트와 다음 주 일정·실적을 하나의 질문으로 엮습니다. `edit.yaml` 의 채널은 `ch-market-daily`.
**완료:** 아래 '주간 종합 제작·비공개 제출 기준'을 통과해 비공개로 올렸거나, 못 올린 사유를 보고했습니다. main 에 해당 프로젝트의 `05_edit/youtube_publish.json` 이 이미 있으면 다시 올리지 않고 기존 주소를 보고합니다. 완료·보류·중복 모두 `ROUTINE_STOP` 을 만들고 이 한 편으로 끝냅니다.

---
## 공통 조사 기준

### 작업 환경
- 결과는 `git push origin HEAD:main` 으로 올립니다(거부되면 `git pull --rebase origin main` 후 다시, 최대 3번).
- 환경이 준비되지 않았을 때만 `pip install -q -r requirements.txt` · `python scripts/install_tools.py`.
- 제작에는 매뉴얼과 해당 포맷을 적용합니다. 업로드 명령 형식은 `docs/24-youtube-publish.md` 를 보되 비공개 범위를 지킵니다.
- `channels/ch-market-daily/ops/next.md` 가 있으면 먼저 읽고, '이번에 바꿔 볼 것' 하나를 이번 편에 반영해 보고에 실험 번호를 적습니다. 매뉴얼과 부딪히면 매뉴얼이 우선입니다.
- 같은 렌더를 되풀이하지 않습니다. 실패하면 원인 한 가지를 고친 뒤 한 번만 다시 합니다.

### 시장 자료와 후속 확인
- 전날 장 마감 뒤의 실적·가이던스·어닝콜도 확인합니다. 월요일은 금요일 미국 장과 주말 소식을 포함합니다. 미국과 한국이 모두 휴장이면 당일 시황 대신 이유를 보고합니다.
- **영상 신호 점검** — `config/signal_watch.yaml` 을 기준으로 합니다.
  - 1차 출처(공시·실적 자료·회사 발표·TrendForce 원문)로 움직임을 확인하면 `inbox/signals/log.md` 에 한 줄(날짜·신호·새 값·출처·어느 쪽을 가리키나)을 남기고 주간 종합이나 후속·심층 후보로 올립니다. 영상에서 말한 것과 반대면 고정 댓글·설명란 정정 후보로 사용자에게 알립니다(올리지는 않음).
  - 날짜가 있는 신호(⏰)는 그날 결과를 적고 `status: done`. 새 시장 영상을 만들면 그 영상의 '다음 소식을 읽는 …'·'틀리는 경우'를 `config/signal_watch.yaml` 에 더합니다.
  - 보고에 '신호 점검' 한 줄(움직인 신호, 없으면 '변화 없음').
- **태그 성적 조사 — 월요일에 한 번:** `python scripts/tag_research.py`. 요청 제한이 걸리면 스스로 멈추며, 우회하지 않고 다음 주에 잇습니다. 새로 생기거나 바뀐 `data/tag_stats.json` 은 월요일 조사 결과에 포함합니다. 영상을 만들 때는 매 편 `yt-pack` 의 '태그 성적'·'검색 자동완성'을 보고 `package.tags` 를 고칩니다.

### 소재 단서
- `inbox/newsletters/<오늘·어제>.md` 의 시장 소재와 `01_research/save_check.md`(save-check 가 만듦)를 봅니다. 영상에 넣을 것은 1차 출처로 다시 확인해 factsheet 에 씁니다.
- SAVE 사이트를 직접 읽지 않습니다(봇 확인·AI 수집 거부). 알림이 없으면 `확인 못 함: 08:00 자동 실행, 알림 없음`.

## 일요일에만 적용하는 주간 종합 제작·비공개 제출 기준
1. **팩트시트:** 1차 출처(SEC 8-K·DART·실적 자료·공식 녹취록·연준 성명)로 원인을 확인한 `01_research/factsheet.md`, `## 해석` 절 포함.
2. **대본:** `episode/scenes.json`. 작업 폴더와 단계 기록은 `config/local_routines/deep-watch-make.md` 의 '실행기' 절과 같습니다. 장면표와 고정 오프닝·마무리를 지킵니다. D2 는 작성자와 다른 `senior` 가 질문·답변의 맥락과 해설이 더한 분석 근거를 검수합니다(인터뷰 시간 비중은 참고용). 판정 주체와 원문이 담긴 통과 기록이 있어야 렌더합니다.
3. **검사·렌더:** `python -m ytflow check <프로젝트> --upto G5`(MUST 실패 0) → `python -m ytflow lab-episode <프로젝트> --until verify`(무료 목소리, 시트를 만들고 `review.json` 을 기다리며 멈춘다). 렌더 뒤 확인할 것:
   - 대본을 쓰지 않은 `senior` 가 `episode/out/qa/contact_*.jpg` 를 보고 `episode/out/review.json` 을 씁니다(형식은 `deep-watch-make.md` 2절 5번).
   - 오프닝 "이어 읽는, 이어 읽는 시장입니다"가 들립니다. 빠졌으면 그 구간만 보완합니다.
   - 겹침·잘림이 없고 모바일에서도 핵심 그래픽·수치와 자막이 읽힘.
3-1. **제목·썸네일** (근거 `docs/55-celebrity-effect.md`):
   - 중심 사건의 **당사자인 이름 있는 사람**(CEO·창업자·투자 대가·중앙은행 수장)이 있으면 제목 후보 1번은 앞 20자 안에 그 이름 + 그 사람의 결정·말 + 숨은 계산(또는 내 계좌로 번역), 썸네일 A 는 `layout: person`(얼굴 크게 + 이름표 + 큰 두 줄 숫자, 따옴표는 영상 속 원본 발언과 같은 말). 정치인 이름을 배경으로 붙이지 않습니다.
   - 사진은 `python -m ytflow archive commons "영문 이름"` 의 PD·CC0·CC BY·CC BY-SA 또는 회사·기관 보도자료 사진만 `04_assets/footage/raw/` 에 두고 `credit` 에 출처를 적습니다. 없으면 숫자 대비(versus)로 만듭니다. 사생활·소문은 쓰지 않습니다.
   - 큰 글씨는 그날 매체 제목에 실제로 반복된 공포·민감 키워드(검은 금요일·블랙 ○○·폭락·쇼크·경고)와 금리·연준 낱말, 사진은 그날 이야기에 나온 핫한 인물·기업. 없는 공포·과장은 쓰지 않습니다.
   - 매체·인사이트에 실제 논쟁이 있으면 'AI 인프라 끝났나? / 반도체 대폭락' 같은 큰 질문을 B·C 중 하나로 만들어 Studio '테스트 및 비교'로 확인하고 반응으로 고칩니다.
   - `package.tags` 는 영상에 실제로 나온 말만으로 그 편의 검색어 15~20개(사건 이름·공포·민감 키워드·기업·인물·거시·한국 고리), `package.hashtags` 는 제목의 핫 키워드 3개. 채널 공통 태그는 `yt-pack` 이 붙입니다(합계 500자 안).
   - 주간 종합과 심층 영상에는 일일 브리핑 전용 지수 띠를 넣지 않습니다.
   - `thumbnail_qa.json` 의 `face_area` ≥ 0.06·`ok` 를 확인합니다.
   - 올릴 썸네일은 `05_edit/thumbnail_pick.json` 의 자동 선택을 쓰고, 이 파일도 커밋합니다. 보고에 고른 썸네일과 점수 이유 한 줄, '테스트 및 비교'에 넣을 나머지 둘을 적습니다.
4. **묶음·인계:** 제목·썸네일·설명란은 `deep-watch-make.md` 2절 7번, `lab-episode <프로젝트> --start verify --until handoff` → `lab-episode <프로젝트> --handoff`, `channels/ch-market-daily/episodes.md` 기록, `check <프로젝트>`. 기획 문서만 커밋해 main 에 반영하고 큰 파일은 로컬 작업 폴더에 보존합니다. Drive 자동 보관은 하지 않습니다.
5. **업로드 전 검수:** `python -m ytflow preflight <프로젝트>`. 주장의 근거·반대 근거, 화면과 음성을 실제로 검수한 뒤에만 `--looked` 를 기록합니다. 제작에 참여하지 않은 `senior` 가 업로드 직전 최종 종합 검수를 한 번 맡습니다. 독립 검수나 최종 판정이 없거나 보류면 업로드하지 않고 사유를 보고합니다.
6. **비공개 제출:** 통과한 완성본만. `yt-publish <프로젝트> --dry-run --at none --privacy private` 에서 제목·재생목록과 private·publishAt null 을 확인한 뒤 `yt-publish <프로젝트> --at none --privacy private`. `05_edit/youtube_publish.json` 에서 주소와 결과를 확인합니다. 공개와 예약은 별도 사용자 요청이 있을 때만 합니다. 실패하면 원인과 미완료 범위를 보고합니다.

## 지킬 것
- 확인된 숫자와 발언만 씁니다. 장중 값을 마감처럼 쓰지 않습니다. 투자 권유 표현과 개인(사인)의 이름은 금지합니다.
- 사이트 차단·봇 확인을 우회하지 않습니다. 다른 1차 출처를 쓰거나 그 이야기를 빼고, 막힌 사실은 보고에 한 줄만 적습니다.
- ElevenLabs 는 사용자가 해당 최종 더빙을 승인한 경우에만 직접 API 로 씁니다. 새로운 결제나 다른 유료 도구는 쓰지 않습니다.

## 일요일 보고 (LOCAL_RESULT.md)
첫 줄: `시장 <날짜>: <올림|초안만|안 만듦> — <제목>`
그 아래 짧게: 유튜브 주소(또는 못 올린 이유), 길이, 목소리(Teo/초안), 심층 후보로 넘긴 이야기, SAVE·뉴스레터 단서 반영 몇 건, 확인 못 해 뺀 것, Studio 에서 사람이 할 것(썸네일 B·C 테스트, 정정 댓글 고정).
