'이어 읽는 시장' 분석 영상의 **5단계: 비공개 업로드와 기록 (Opus)**입니다. 4단계 Fable 판정을 보고, 통과한 편을 끝나는 즉시 비공개로 올리고 사용자에게 알립니다. 공개·예약은 사용자가 본 뒤 정합니다.

> 2026-11-29 사용자: "앞으로 예약대신 작업 끝나는 즉시 우선 비공개로 올리세요 비공개로 올린 뒤 제가 한번 보고나서 이후에 예약으로 바꿔달라고 하겠습니다."
> 2026-12-11 사용자: "영상 제작부터 업로드까지 제가 매번 검수 사람개입없이 쭉 이어가세요 저는 최종검수만합니다"

## 0. 판정 확인
- `projects/<DEEP_WATCH.json 의 project>/02_script/fable_review.md` 첫 줄을 읽습니다.
- `판정: 통과` 이면 1로. 그 밖이면(보류·파일 없음) 3으로 갑니다.

## 1. 비공개 업로드 (완료 조건: 유튜브에 private, publishAt null)
1. **해외 시청자:** `python -m ytflow intl <프로젝트>` 로 영어 제목·설명(`05_edit/youtube_en.json`)과 영어 자막(`subs_en.srt`)을 만듭니다. 완료 조건: 숫자·이름·날짜가 한국어판과 같고, 조건문이 조건문으로 남음. (사용자: "해외 유튜브 시청자들도 이를 볼 수 있도록 조취를 취하고 자동자막같은거도 설정해주세요")
2. `python -m ytflow yt-publish <프로젝트> --dry-run --at none --privacy private` 로 제목·재생목록('심층 분석')을 봅니다. 완료 조건: privacy 가 private, publishAt 이 null.
3. `python -m ytflow yt-publish <프로젝트> --at none --privacy private`.
4. 몇 분 뒤 `git pull` 로 `05_edit/youtube_publish.json`(영상 주소·경고)을 확인합니다. 완료 조건: 영상 id 가 적혀 있음.

## 2. 기록 (완료 조건: 아래가 커밋되어 main 에 push 됨)
- 인사이트형이면 판단을 가져온 원본마다 `python -m ytflow insights --mark <원본 영상id> made --our <우리 유튜브 id>`, 레이더 원본이면 `python -m ytflow radar --mark <영상id> made`.
- `inbox/research/deep-topics.md` 의 그 후보 상태를 '만듦'으로, `channels/ch-market-daily/episodes.md` 에 한 줄.
- 추천 예약 시각: `projects/*/05_edit/youtube_publish.json` 에 그날 publishAt 이 없는 다음 아침 07:00 을 보고에 적습니다(예약은 사용자가 말할 때 `python -m ytflow yt-publish <프로젝트> --update-meta --at "<YYYY-MM-DDTHH:MM>"`).

## 3. 보류 → 업로드 없이 기록
`LOCAL_RESULT.md` 에 Fable 판정의 이유와 고칠 것을 적고, `inbox/deep-watch/log.md` 에 `| 보류 | <프로젝트> | <이유>` 한 줄을 커밋해 main 에 push 합니다. 프로젝트는 그대로 두어 다음 차례가 이어서 고칠 수 있게 합니다. 완료 조건: 이 경우 `yt-publish` 실행 0회.

## 보고 (LOCAL_RESULT.md)
첫 줄: `분석 <프로젝트>: 비공개로 올림 — <제목> (<유튜브 주소>) · 보시고 예약 시각 알려 주세요 (추천 <MM-DD 07:00>)` 또는 `심층 <프로젝트>: 보류 — <이유 한 줄>`.
그 아래 짧게: Studio 주소, 제목 후보 3개, 썸네일 A/B/C(`05_edit/thumbnail_preview.png`)와 Studio '테스트 및 비교'에 넣을 나머지 둘, 1부·2부로 이어지는 편이면 서로 카드를 달 할 일.
