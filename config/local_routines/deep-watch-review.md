'이어 읽는 시장' 분석 영상의 **3단계: 검수와 비공개 업로드**다(심층 감시·아침 작업 공통).

**목표:** 2단계가 만든 영상을 **네가 직접 한 번 검수**해, 통과한 편만 즉시 비공개로 올리고 사용자가 보고 예약을 정할 수 있게 알린다.

**완료:** 아래 둘 중 하나.
- 통과: 1절을 모두 만족하고, 비공개·예약 없음으로 올라가 `05_edit/youtube_publish.json` 에 영상 주소가 있고, 기록과 보고를 남겼다.
- 보류: 올리지 않았고, 무엇이 왜 틀렸고 무엇이 필요한지 3절대로 남겼다.

**지킬 선**
- 공개·예약은 하지 않는다. 예약 공개로 바꾸는 것은 사용자가 본 뒤 요청할 때만.
- 검사를 끄거나 preflight.json 을 손으로 쓰지 않는다.
- 작성자와 독립된 검수 없이 통과 처리하지 않는다.
- 사실이 틀렸거나 심층 구조가 무너졌으면 고치려 하지 말고 **보류**한다. **작게 고칠 수 있는 것**(문장 하나, 자막 표기, 썸네일 글자, 설명란)만 직접 고치고 렌더를 **한 번만** 다시 한 뒤 1·7을 다시 본다.

## 실행기 편 검수 (시장 심층은 랩 실행기 `lab-episode` 로 만듦, 아래와 다르면 이 절이 우선)
- **증명:** `05_edit/lab_proof.json` 이 있고 `engine: langgraph`·`review.verdict: pass`·`lab.dirty: false`·`lab.check_ok: true`, `final_sha256` 이 `05_edit/final.mp4` 와 같다. 없거나 다르면 보류하고, 고치는 길은 2단계의 `lab-episode --handoff`.
- **눈 검수 기록:** `projects/<p>/episode/out/review.json` 의 `by` 가 대본을 쓴 세션이 아니고 `looked_at` 이 `episode/out/verify.json` 의 `sheets` 와 같다. 그 시트 `episode/out/qa/contact_*.jpg` 를 너도 직접 본다.
- **이미지 적극, 그래프 자제:** 사진·문서·원음 없이 그래프만 이어지는 구간이 있으면 보류.
- **종합 검수(7):** `python -m ytflow preflight <프로젝트>` 가 랩 증명·단계별 통과 기록·시트 해시를 함께 확인한다. 하나라도 빠지면 업로드가 막힌다.

## 0. 준비
`DEEP_WATCH.json`(판단 단계의 질문·각도)과 2단계 보고를 본다. 프로젝트는 `projects/<DEEP_WATCH.json 의 project>`. 근거 검수가 있으면 따른다.

## 1. 검수 — 모두 통과해야 올린다
0-1. **되풀이 목록:** `manual/templates/market-analysis.md` 표를 줄마다 이 편의 프레임(`episode/out/qa/contact_*.jpg`·원문 확대·끝 화면)과 대본으로 확인한다. 한 줄이라도 다시 나왔으면 보류하고 어느 줄인지 보고 첫 줄에 적는다.
1. **자동 검사:** `python -m ytflow check <프로젝트>` MUST 실패 0, `episode/out/verify.json` 의 길이 차·음량·봉우리 ok.
2. **목소리:** 렌더 로그에 오류가 없고 자막과 싱크가 맞는다. 초안의 무료 더빙(edge)은 보류 사유가 아니다. ElevenLabs 판은 사용자가 비공개 초안을 보고 통과시킨 뒤에만 만든다.
3. **사실 — 문장마다:** `episode/scenes.json`(say·params·bite)의 숫자·발언·날짜가 `01_research/factsheet.md` 와 하나씩 맞는다. 찾을 것: ✅ 출처 없는 숫자, '재확인 필요'를 단정한 문장, 마감처럼 쓴 장중 값, 미국·한국 날짜 혼동, 원문과 다른 번역. 의심 가는 핵심 숫자 2~3개는 1차 출처를 다시 연다.
3-1. **기승전결:** `02_script/script_review.md` 에 `## 기승전결 검수 (Opus)` 통과가 있다. 없거나 그 뒤 내레이션이 바뀌었으면 이 최종 검수 안에서 네가 일곱 물음으로 판정하고, 통과하지 못하면 보류.
4. **심층다운가:** 질문 하나 · 이름 있는 주장 3~4개를 장마다 해부(논리 사슬 → 받치는/어긋나는 데이터 → 판정) · 반대 주장도 같은 무게 · 직접 계산 장 · 판가름 숫자·날짜 · '만약에' 변수. 소식 나열이면 통과가 아니다.
5. **법·권리·안전:** 투자 권유 표현 없음, 사인(私人) 이름·사생활 없음, 설명란(`05_edit/youtube.md`)에 원본 주소·사진 출처.
6. **제목·썸네일:** 영상 안 숫자와 같음, 심층에 날짜·'심층'·지수 띠 없음, 없는 공포·과장 없음, `thumbnail_qa.json` ok. **이름 + 따옴표 발언** 제목이면 그 말을 원본에서 실제로 했는지(번역이면 뜻이 같은지) 확인.
6-1. **이 편의 모양 (docs/63-source-radar.md):** 사람의 말에서 출발하고, 끝이 권유 없이 한국 투자자의 종목으로 묶이고, 설명란에 원본 번호 목록과 날짜가 있다. `DEEP_WATCH.json` 의 deadline 을 넘겼으면 보고에 적는다(올리기는 함).
7. **눈으로:** `python -m ytflow preflight <프로젝트>` → 출력에 나온 시트(`episode/out/qa/contact_*.jpg`)를 직접 보고 → 문제 없으면 `--looked`.
7-9. **풀이 과정 기록:** topic_decision · assumptions · script_plan · cuts_notes · intent · shotlist_kst · elements · verification · revision_log · packaging 이 다 있다. 빠진 단계는 판정할 수 없음(✗)이므로 넘기기 전에 채운다.
8. **'고칠 것' 해소:** `02_script/script_review.md` 의 `### 고칠 것` 항목마다 `episode/scenes.json` 에서 고쳐졌다. 남은 것이 작으면 직접 고치고, 주장의 주어·근거가 틀린 것이면 **보류**.
8-0. **종합 검수:** `02_script/final_review.md` 에 ✓/△/✗ + 근거로 적는다. ✗ 하나면 보류.
   - A. 제작 축 열 개(주제·장르·구성·시의성·화자·시간 구조·재료·포맷·깊이·확실성)마다 선택(베이스 대비 타당)·구현(대본·장면·프레임에 드러남)·품질
   - B. 모든 축에 걸친 점검(기획↔구현 일치·개선 타당성·남은 개선·모순·사실·자체 검수 정직성)
   - C. 편집의 기승전결
8-0a. **상세 검수 자료 재사용:** 있으면 재사용하고 근거가 부족한 부분만 다시 확인한다.
8-0b. **논리·자료:** 장면마다 가설 계산의 가정 민감도·일반화 문장의 반례·부재 주장의 원문 확인·기사 숫자의 원본 공시 대조를 본다. 계산은 맞는데 문장이 틀린 곳이 있으면 보류.
8-0c. **주장과 반론의 짝:** 반대편·'두 시각' 장면마다 그 반론이 겨누는 주장(장면·사람)을 적는다. 다른 회사·다른 주장을 겨누면 보류하거나 '남은 위험'으로 바꾼다.
8-0d. **결의 의견 정리는 vs 구도:** 의견을 정리하는 결에 대조되는 두 의견의 `versus` 장면이 있다(목록으로만 끝나면 고친다). 두 의견은 같은 질문에 대한 반대 결론이고 이름·기관·날짜가 보인다.
8-1. **장면표대로:** `02_script/shotlist_kst.md` 가 없으면 보류. 설명 장면마다 3초 간격 큰 프레임(`episode/out/qa/` 시트)으로 장면별 '체크'를 하나씩 보고 '검수 결과'(✓/✗ + 장면 안 몇 초)를 채운다. 그림 안 글자 겹침, 그림 종류와 내용의 어긋남, 뭉개진 화살표, 말과 함께 바뀌지 않는 화면을 특히 본다. ✗ 가 있으면 고치거나 보류.
9. **기준 영상 셋과 나란히 (deep-watch-make.md 3-2):** 체크리스트 오른쪽이 차 있고, 설명 화면이 말이 여러 문장 넘어가는 동안 바뀌고, 장 표지가 빈 검은 화면이 아니다(프레임은 `episode/out/qa/` 시트). 아니면 작게 고치거나 보류.

## 2. 통과 → 즉시 비공개 업로드
0. **추천 예약 시각**은 보고에만 적는다: 비어 있는 다음 아침 07:00(`projects/*/05_edit/youtube_publish.json` 에 그날 publishAt 이 없는 날).
0-1. **해외 시청자:** `python -m ytflow intl <프로젝트>` 로 영어 제목·설명(`05_edit/youtube_en.json`)과 자막(`subs_en.srt`)을 만들고, 숫자·이름·날짜가 한국어판과 같고 조건부가 단정으로 바뀌지 않았는지 확인한다. yt-publish 가 함께 붙인다(이미 올린 영상은 `intl --apply`).
1. `python -m ytflow yt-publish <프로젝트> --dry-run --at none --privacy private` 로 제목, privacy = private, publishAt = null, playlist = null(비공개라 정상)을 확인한다.
2. `python -m ytflow yt-publish <프로젝트> --at none --privacy private --via here`(증명한 원본 그대로)
2-1. 보고 첫 줄과 휴대폰 알림에 '비공개로 올림 — 보시고 예약 시각 알려 주세요', 영상 주소·Studio 주소, 추천 예약 시각, 제목 후보 3개·썸네일 A/B/C(`05_edit/thumbnail_preview.png`)를 적는다. 1부·2부로 이어지는 편이면 서로 카드(Studio 에서만 됨)를 달 할 일도 적는다. 사용자가 통과시키면 `review <프로젝트> --pass` 로 기록하고 ElevenLabs 판을 만들어(`deep-watch-make.md` 2절 6번) 이 지시문 1절과 0-1·1·2 를 다시 한다(무료 목소리 초안은 공개·예약이 거절된다). 그 판의 예약은 `python -m ytflow yt-publish <프로젝트> --update-meta --at "<YYYY-MM-DDTHH:MM>"`(제목을 바꾸라 했으면 youtube.md 제목 1번을 먼저 고침).
3. `05_edit/youtube_publish.json`(영상 주소·경고)을 확인한다. 이 파일과 `state.json` 은 4의 커밋에 넣는다(예약이 `main` 의 기록을 읽음).
4. 기록 → 커밋해 main 에 push:
   - 인사이트형: 판단을 가져온 원본마다 `python -m ytflow insights --mark <원본 영상id> made --our <우리 유튜브 id>`
   - 레이더 원본: `python -m ytflow radar --mark <영상id> made`
   - `inbox/research/deep-topics.md` 의 그 후보 상태 '만듦', `channels/ch-market-daily/episodes.md` 한 줄

## 3. 보류 → 올리지 않음
`LOCAL_RESULT.md` 에 무엇이 왜 틀렸는지·고치려면 무엇이 필요한지 적고, `inbox/deep-watch/log.md` 에 `| 보류 | <프로젝트> | <이유>` 한 줄. 프로젝트는 이어서 고칠 수 있게 그대로 둔다.

## 보고 (LOCAL_RESULT.md)
첫 줄: `분석 <프로젝트>: 비공개로 올림 — <제목> (<유튜브 주소>) · 보시고 예약 시각 알려 주세요 (추천 <MM-DD 07:00>)` 또는 `심층 <프로젝트>: 보류 — <이유 한 줄>`.
그 아래 짧게: 검수에서 고친 것, 다시 확인한 1차 출처, 길이, 고른 썸네일과 Studio '테스트 및 비교'에 넣을 나머지 둘.
