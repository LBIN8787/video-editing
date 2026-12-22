'이어 읽는 시장' 심층(분석) 영상의 **2단계: 제작**이다.

**목표:** 1단계(판단, Opus)가 "만든다"고 정한 소재 하나를, 3단계(검수)가 바로 확인할 수 있는 완성본 한 편으로 만든다.

**완료**
- 독립 D2 판정이 렌더 전에 기록돼 있고, 독립 눈 검수가 `pass` 다.
- `lab-episode --handoff` 가 `05_edit/final.mp4`·`lab_proof.json`·`subs.ass` 를 옮겼고, 제목·썸네일·설명란이 있다.
- 기획 문서가 main 에 push 됐고, `LOCAL_RESULT.md` 가 아래 '보고' 형식이다.

**지킬 선**
- 유튜브에 올리지 않는다. 비공개 업로드는 3단계, 공개·예약은 사용자가 평가한 뒤에만.
- 대본을 쓴 세션이 자기 대본을 통과시키지 않는다.
- 검사를 끄거나 렌더 관문을 우회하지 않는다. waiver 는 사용자 승인 문구가 있을 때만.
- 투자를 권유하지 않는다.
- 같은 렌더를 되풀이하지 않는다. 실패하면 원인 한 가지를 고친 뒤 한 번만 다시 한다.

최신 main 의 AGENTS.md 를 따라 시장 포맷의 **중심 영상과 검증 자료 고르기**를 모든 유형·시한성 판단보다 먼저 적용하고, 후보별 중심 발언과 검증 자료를 분리해 기록한다.

## 실행기 — 워크플로 랩 그래프 하나 (아래 절보다 우선)
시장 심층 편은 랩 실행기(`orchestration.market_episode`, 계약은 랩 `docs/market-episode.md`)를 **`python -m ytflow lab-episode <프로젝트>`** 로 불러 만든다. `hybrid`·`02_script/hybrid.json`·디자인 게이트는 쓰지 않는다. 작업 폴더는 `projects/<프로젝트>/episode/`:
- `brief.json` — 잠긴 질문(= `DEEP_WATCH.json` question), 시청자 질문, `user_direction`(사용자 지시 원문)
- `scenes.json` — 장면마다 `kind`·`role`·`say`·`params`·`bite`
- `ledger.json`(블록 기록) · `media/`(사진·문서 그림) · `src/`(원음과 `bite_words.json`)

단계마다 `python -m ytflow lab-episode <프로젝트> --route <단계>` 가 만드는 `episode/out/route/<단계>.md` 의 블록·스킬을 따르고 기록을 남긴다. 멈추면 `episode/out/repair.json` 이 알려 주는 스킬을 읽는다. 기록 없이 단계를 건너뛰지 않는다.

- **장면은 랩 블록으로만**(`V:<블록>`, 목록은 랩 `shared/visual/mkt-vis-making/hf-blocks.md`). 글·숫자는 모두 `params` 로 넣는다. 필요한 그림이 없으면 회차 폴더에 그리지 않고 랩 `orchestration/market_episode/blocks_hf.py` 에 params 방식 블록을 더해 `PARAMS` 에 등록하고, `test_blocks_hf` 통과 뒤 랩 main 에 push 해서 쓴다. 이 예약 실행에서 그럴 수 없으면 있는 블록으로 만들고 보고에 적는다.
- **이미지 적극, 그래프 자제 (2026-12-20 사용자):** 사진(`V:photo`)·원문 문서(`V:doc`)·원음(`V:bite`)을 먼저 고른다. 그래프 블록(decel·gm·tam·tanks 등)은 사진·문서로 보일 수 없는 숫자에만 쓰고, **그래프만 남는 장면**(사진·문서·원음 없이 막대·선만 몇 장 이어지는 구간)은 만들지 않는다.

## 0-0. 시작 확인과 승인 지점
1. **맨 먼저 `python scripts/fresh_check.py --strict`.** 실패하면 아무것도 만들지 않고 `ROUTINE_STOP`, `LOCAL_RESULT.md` 첫 줄 `심층 제작: 멈춤 — 최신 main 아님`.
2. **사람을 기다리지 않고 이어 간다.** `python -m ytflow user-ok` 의 `--quote` 에는 판정 원문을 그대로 적는다.
   - **D1(주제)** = 1단계 Opus 의 "만든다" 판정(`DEEP_WATCH.json` 의 질문·각도·고른 이유). 질문·각도·자료(최신 자료 날짜 포함)를 `inbox/decisions/<날짜>-<project>-D1.md` 에 남기고 `user-ok <프로젝트> D1 --quote "<판단 원문>"`.
   - **D2(대본)** = 대본을 쓰지 않은 Agent(senior) 검수. 팩트시트·대본·팩트체크 뒤 **렌더 전에** `inbox/decisions/<날짜>-<project>-D2.md` 를 대본·대본 검수 기록과 함께 넘긴다. 카드 내용: ① 원본 발언 구간 목록(누가·언제·어디서·첫 구절·길이) ② 발언 시간과 설명 시간 ③ 새 자료와 옛 발언이 달라진 점(어긋나면 대본 전에 알림). 통과면 `user-ok <프로젝트> D2 --quote "<판정 원문>"`, 기각이면 사유대로 대본·자료를 고쳐 다시 받는다. 기록이 없으면 `gate.check_before_render` 가 렌더를 막는다.
   - **D3·D4** = 3단계 최종 검수 한 번.
3. 렌더 전 검사 MUST(`hypothesis-wording`·`no-speech-cap`·`latest-axis`)에 걸리면 대본·자료를 고친다.

## 0. 준비
- **`manual/templates/market-analysis.md` 를 가장 먼저 읽는다.** 되풀이 목록은 줄마다 이 편에서 어떻게 지켰는지 `02_script/shotlist_kst.md` 맨 위에 체크한다. 화면 모양(잠금 표)·3D·원리 먼저는 이 템플릿이 본보기·최근 편보다 앞선다.
- AGENTS.md, manual/README.md, docs/24-youtube-publish.md 의 절차와 공통 매뉴얼의 대본 구성·재작성 기준, 시장 포맷, video-script 를 따른다. 어닝콜이면 어닝콜 해부.
- **`DEEP_WATCH.json`**(작업 폴더 맨 위): project·kind·person·quote·question·new_angle·korea_tie·sources·insights_to_find·deadline. 질문과 각도를 지키고 **deadline 전에 공개될 수 있게** 범위를 정한다. 바꿔야 하면 이유를 보고에 적는다.
- **클라우드 일감(`queue_file` 이 있음)이면** 맨 먼저 그 파일을 `inbox/deep-watch/done/` 으로 `git mv` 하고 `status: taken`·`taken_at` 을 적어, `inbox/deep-watch/log.md` 의 `| 제작 시작 | <project> | (PC)` 한 줄과 함께 커밋해 main 에 push 한다.
  - 같은 프로젝트가 이미 main 에 있거나 `deadline` 이 지나 늦은 편이 되면(사건형 큰 날+72시간·원본형 공개+12일 넘음) 만들지 않는다: done 파일에 `status: expired` 와 이유, log 한 줄, `ROUTINE_STOP`, `LOCAL_RESULT.md` 첫 줄 `심층 제작: 지남 — <project> <이유>`.
  - '원문 미확인' 표시는 여기서 원본으로 확인하고, 확인이 안 되면 보류한다.
- 같은 이름의 프로젝트가 이미 main 에 있으면 만들지 않고 보고한다.
- **이 편의 모양 (docs/63-source-radar.md):** 여는 장면은 그 사람의 원본 발언, 제목 후보 1번은 **이름 + 따옴표 발언**(원본에서 확인한 말 그대로). 사건형은 '큰 날 + 이름 있는 n명은 뭐라 했나'(사람마다 원본 발언 → 근거 → 판정), 원본형은 그 한 편을 깊게(원문 해부·말과 장부 맞대기). **끝은 한국 투자자의 종목으로 묶고**(`korea_tie`) 무엇을 보면 되는지 말한다.
- `channels/ch-market-daily/ops/next.md` 가 있으면 '이번에 바꿔 볼 것' 중 심층에 맞는 것을 반영한다.
- 프로젝트 edit.yaml 에 `channel: ch-market-daily` 를 넣는다(목소리 Teo·유튜브 설정).
- push 는 `git push origin HEAD:main`. 거부되면 `git pull --rebase origin main` 후 다시, 최대 3번.
- **시장 움직임 조사 노트(참고 소스):** `E:/ytflow-local/_local/market-move-research/YYYY-MM-DD.md`(KST)의 오늘 노트, 없으면 가장 최근 노트를 읽고 **세션 날짜를 이 편의 날짜 기준과 대조**한다. 낡았으면 '<날짜> 기준'으로 밝혀 배경으로만 쓴다. '왜 지금 / 메커니즘 / 팩트시트'에 관련 있을 때만, **원본 출처를 열어 직접 확인한 것만** 주소와 함께 `factsheet.md` 에 ✅ 로 옮긴다. 원인 후보가 여럿이면 대안과 시각 차이를 함께 두고 하나로 단정하지 않는다. 노트는 git 에 넣지 않는다.

## 1. 심층 기준
**소재**
- 중심 영상의 확보·권리·발언 맥락이 미확인이면 보류하고, 필요한 원본과 구간을 대기 목록에 남긴다.
- 시장 사건이면 당사자의 **원본 발언**(인터뷰·기자회견·어닝콜·공식 방송, 공식 채널)을 찾아 `python -m ytflow clip-fetch <프로젝트>` 로 받는다(docs/50-clip-lane.md, 본인 브라우저 로그인, 구간 시간 상한 없음).
- **인물 인사이트 편:** 레이더(`inbox/radar/<오늘>.md`)에 이름 있는 투자 대가·CEO 의 **새** 인터뷰·연설·주주 서한·공개 발언이 있고 공식 채널 원본이 있으면 시장 사건보다 먼저 후보로 본다. 제목 "○○가 말하는 □□ / ○○의 경고 + 숫자", 썸네일은 그 얼굴, 본문은 통째 번역이 아니라 짧은 인용 + 해설.
- 후보는 `inbox/research/deep-topics.md` 에서 그날 브리핑과 이어지는 것부터 고른다. 매일 메일함(뉴스레터)·`inbox/newsletters`·`inbox/save` 의 새 후보를 그 파일에 더하고, 만든 후보는 상태를 바꾼다.

**구성 — 질문 하나를 끝까지 해부한다**
- **이름 있는 주장 3~4개**를 장 하나씩 + **이 채널의 계산·해석 장** 하나 + 판가름 숫자·날짜.
- 장마다: 원본 발언 → 논리 사슬(전제 → 그래서 → 결론, 2~4고리) → 고리마다 받치는/어긋나는 데이터와 출처 → 직접 계산(비율·배수·시나리오) → 판정과 한계.
- 중심 주장과 반대 주장을 같은 무게·깊이로 다루고, **어느 고리에서 갈리는지**와 **무엇이 나오면 누가 맞는지**(날짜 있는 판가름 숫자)를 보인다. 화면은 고리 그림(설명 무대·증거판).
- 소식을 늘어놓는 장(한 달 시세 막대, 다른 회사 소식)은 브리핑 몫이므로 넣지 않는다. 브리핑과 같은 장면·문장을 반복하지 않고, 브리핑에서 말한 숫자는 근거로 한 번만 짚는다.

**발언마다 자료 영상**
- 이름 있는 사람의 주장·발언마다 공식 영상(본인·기관·회사 → 방송사 공식 채널)의 그 구간을 `bite` 로 넣는다. `yt-dlp "ytsearch8:이름 주제"` 로 고르고, 소리를 받아 faster-whisper 로 문장 위치를 찾는다.
- 인용 카드는 공식 영상을 못 찾았을 때만 쓰고, 팩트시트 `## 영상 소스` 에 찾아본 곳과 못 찾은 이유를 적는다.
- 구간 받기가 멈추면 `config/pipeline.yaml` clips.format(한 파일 720p 먼저)을 확인한다.

## 2. 만들기
1. **팩트시트** `01_research/factsheet.md` — 1차 출처로 확인. `## 자료 지도`·`## 매체 프레임`·`## 인사이트`(주인공 판단, 찬반이 갈리는 판단이면 + 반박, 별개면 반박 칸 없음)·`## 주장 해부`·`## 영상 소스`·`## 해석`. 미국·한국 날짜를 따로 적는다.
2. **원본 발언** — `DEEP_WATCH.json` sources 의 공식 영상에서 주장마다 구간을 찾아 `bite`(`clip-fetch`).
3. **대본** — `episode/scenes.json` 의 `say`. 주어는 앞으로에 대한 누군가의 판단이고 소식은 근거로만 쓴다.
   - **기** 결론 발언 + 영상 전체의 질문 하나(제목과 같은 말) · **승** 고리마다 근거, 장 끝마다 다음 장을 부르는 한 줄 · **전** 확인된 뒤집기 한 번(둘 다 놓친 숫자·말과 행동이 다른 장면·우리 가설 계산) · **결** 그 질문에 한 줄 답(조건) + 판가름 날짜 하나, 볼 숫자 목록은 한 장, 마지막 화면은 답 한 줄. 기·승·전·결 장면 번호와 질문 한 줄을 `02_script/intent.md` 에 적는다.
   - 안의 순서(드러켄밀러 편 틀): 주 시청자 니즈로 여는 질문 → **결론 먼저**(믿을 만한 사람의 입으로 첫 30초 안) → 원리는 궁금해진 뒤 천천히, 줄이지 않고 쉬운 말로(왜? → 이유·근거 → 틀릴 경우) → 결론으로 닫기. 장마다도 결론 한 줄 먼저.
   - 원음 장면(`role: open`, `V:bite`) 바로 뒤가 `role: question` 장면이고, 잠긴 질문과 `claim`(잠정 답 한 문장, `say` 안에 그대로)을 말한다. 아니면 그래프 script 단계가 막는다.
   - 해설 화면은 글 카드가 아니라 문장을 연기하는 모션그래픽, 시점 표현은 날짜 기준.
   - 본보기: `projects/20261218-market-deep-micron-call-2028/05_edit/lab_proof.json` 의 질문·장면 순서, 랩 `orchestration/market_episode/examples/micron_1217_blocks.json` 의 params 모양.
   - 대본 뒤 '만약에 검수'.

3-0. **논리·자료 검수** — `02_script/script_review.md` 에 장면마다 적고, 하나라도 걸리면 대사를 고친 뒤 렌더한다.
   ① 가설 계산의 가정: 실제 값이 1차 자료(10-Q·8-K·실적 발표)에 있으면 그 값으로, 가정을 바꿔도 결론 문장이 서나 ② 일반화 문장의 반례 ③ '공개 안 됨·없다·처음' 같은 부재 주장은 원문을 찾아본 뒤에만 ④ 기사 숫자는 원본 공시와 대조, 기준이 다르면 섞지 않음.

3-1. **기승전결 검수 (Opus)** — 스스로 일곱 물음을 확인한 뒤, 대본을 쓰지 않은 Agent `senior` 에 `02_script/intent.md`, 내레이션(`episode/scenes.json` 의 say·bite 자막 문장만), 전(轉) 근거의 팩트시트 줄만 넘겨 일곱 물음의 판정을 받는다. `02_script/script_review.md` 의 `## 기승전결 검수 (Opus)` 에 판정과 이유를 적는다. '고침'이면 고쳐 다시 묻고 통과 전에는 렌더하지 않는다. 두 번 고쳐도 통과하지 못하면 만들지 않고 보류 이유를 보고한다.

3-2. **화면 — 장면표와 블록** — `02_script/shotlist_kst.md`(템플릿 `manual/templates/kishotenketsu-shotlist.md`)에 장면마다 의도·근거·블록(`V:*`)·체크를 적는다. 장면표 없이 렌더하지 않는다. 말이 몇 문장 넘어가는 동안 화면이 그대로면 `params` 의 `k`·`off`(문장 번호·초)로 요소를 나눠 등장시키거나 장면을 나눈다. 원문 확대는 `V:doc`(`marks[].box` 원본 px), 사진 위 숫자는 `V:photo` `chips`. 풀이 과정 기록(`manual/templates/process-notes.md`)도 채운다.

4. **초안(무료 목소리 edge)** — D2 통과 뒤 `python -m ytflow lab-episode <프로젝트> --until verify`. 시트를 만들고 `review.json` 을 기다리며 멈추면 5로 간다. 다른 이유로 멈추면 `episode/out/repair.json`·`out/route/<단계>.md` 의 스킬을 읽고 고쳐 한 번만 다시. 원음은 `clip-fetch` 로 받은 파일을 `bite.file` 에 작업 폴더 기준 상대 경로(`../04_assets/footage/…`)로 적는다.
5. **눈 검수** — 시트 `episode/out/qa/contact_*.jpg` 를 **대본을 쓰지 않은 Agent(senior)** 에게 넘겨 겹침·잘림·화면 숫자=자막 숫자·그래프만 남는 장면을 보게 하고, 그 판정으로 `episode/out/review.json` 을 쓴다: `{"by": "<검수자>", "looked_at": {시트 경로: sha256 — out/verify.json 의 sheets 와 같게}, "findings": [...], "verdict": "pass"}`. 불합격이면 고쳐 4부터.
6. **목소리는 무료 초안 그대로 넘긴다.** ElevenLabs 최종본은 사용자가 비공개 초안을 통과시켜 `python -m ytflow review <프로젝트> --pass` 가 기록된 뒤에만 `lab-episode --start voice --engine el --until verify` → 5 → 8 로 만들고, 길이가 달라지므로 챕터(7)와 영어 자막(`intl`)을 새로 만든 뒤 `check` → `preflight --looked` 를 다시 한다.
7. **제목·썸네일·설명란**
   - `02_script/package.json` 에 `{"package": {...}}`(hybrid.json 의 package 와 같은 모양: title·title_options 3개·title_why 3개·thumbnails A/B/C·tags 15~20) → `python -m ytflow thumbnail <프로젝트>` → `05_edit/thumbnail_pick.json`.
   - 설명란 `05_edit/youtube.md` 는 `yt-pack` 없이 직접 쓴다: 챕터(`python -m ytflow lab-episode <프로젝트> --chapters` 의 줄), **원본 번호 목록과 날짜**(①②③… 사람·매체·원본 제목·공개 날짜·주소), 사진 출처·라이선스, 면책.
   - 랩 블록 `pr-title`·`pr-thumbnail`·`pr-description` 기록을 `episode/ledger.json` 에 남긴다.
8. **인계** — `python -m ytflow lab-episode <프로젝트> --start verify --until handoff` → `episode/out/proof.json`(랩 판본 깨끗함·검수 pass·final 해시) → `python -m ytflow lab-episode <프로젝트> --handoff`(증명과 다르면 거절) → `python -m ytflow check <프로젝트>` MUST 실패 0(주제 기록 `01_research/topic_brief.json` 포함, 형식 `schemas/topic_brief.schema.json`). 완성본은 로컬에 보존하고 기획 문서(작업 폴더의 json·md 포함, `episode/out` 은 proof·review·verify·timeline 만)만 커밋한다. Drive 보관은 사용자가 요청한 경우에만.

## 보고 (LOCAL_RESULT.md)
첫 줄: `심층 제작 <프로젝트>: 렌더 끝 — <제목 후보 1>`. 못 끝냈으면 `심층 제작 <프로젝트>: 못 끝냄 — <이유>` 로 쓰고 작업 폴더 맨 위에 `ROUTINE_STOP` 을 만든다(3단계로 넘어가지 않음).
그 아래 짧게: 길이, 목소리(Teo/초안), 원본 발언 몇 구간, 인사이트 몇 명, 확인 못 해 뺀 것, 검수자가 특히 볼 곳.
