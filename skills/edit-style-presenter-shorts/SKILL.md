---
name: edit-style-presenter-shorts
description: 말하는 사람 쇼츠 스타일(본인이 카메라에 대고 말한 영상 → 쉼을 자른 점프 컷·번갈아 펀치 인·9:16·훅 제목·말하는 순간 바뀌는 큰 자막·끼워 넣는 카드)로 세로 쇼츠를 만든다. 사용자가 촬영 영상을 줄 때만 쓴다.
---
# 말하는 사람 쇼츠 (`styles/presenter-shorts/STYLE.md`)
1. 촬영 영상을 `04_assets/footage/` 에, `02_script/presenter.json` 작성(source, lang, start/end, face_x, hook, keywords, inserts, punch, gap).
2. `python -m ytflow presenter <프로젝트>` → `05_edit/final.mp4`.
3. 프레임 확인(완료 조건: 훅이 3초, 자막이 다른 요소와 겹친 프레임이 0, 카드가 얼굴 밖에 있음, 컷마다 말이 끝난 자리에서 끊김).
4. 재료는 본인 촬영·퍼블릭 도메인 영상으로만 채웁니다(완료 조건: `presenter.json` 의 `source` 가 본인 촬영 또는 퍼블릭 도메인 출처).
