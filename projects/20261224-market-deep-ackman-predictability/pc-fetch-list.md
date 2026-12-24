# PC 에서 받을 것 — 애크먼 편

**완료 조건:** 아래 명령이 끝나 `pc_out/` 의 `ackman_*.zip`, `words.json`, `manifest.json` 이 사용자의 비공개 Google Drive 폴더 "애크먼 편 제작 파일" 에 올라가 있다. 이 저장소는 공개이므로 원음·화면·목소리는 Drive 에만 둔다.

```
git fetch origin claude/project-thread-3anrbk
git worktree add ../ackman-fetch origin/claude/project-thread-3anrbk
cd ../ackman-fetch/projects/20261224-market-deep-ackman-predictability
<제작 런타임 python> -X utf8 pc_fetch.py
```

유튜브가 로그인 확인을 요구하면 거기서 멈추고 사용자에게 알린다.

| 받을 것 | 내용 | 나오는 파일 |
|---|---|---|
| 원본 | youtube.com/watch?v=DDNt5vKpK9Y, 1080p 이하 + 영어 원음 | `source.mp4` (PC 에만 둠) |
| 원음 구간 | 아래 8구간, 앞뒤 6초 여유 | `ackman_audio_N.zip` |
| 정지 화면 | 구간 안 8초마다 1920폭 | `ackman_frames_N.zip` |
| 받아쓰기 | faster-whisper medium.en, 단어 시각 | `words.json` |
| 무료 목소리 | edge `ko-KR-InJoonNeural`, 기본 속도·높이, `pc_voice_lines.json` 의 문장마다 한 파일 | `ackman_voice_N.zip` |

| 구간 | 원본 시각 | 내용 |
|---|---|---|
| B01 | 40:52.0 ~ 41:50.0 | 애크먼의 답 |
| B02 | 15:45.0 ~ 16:31.5 | 좋은 회사의 뜻 |
| B03 | 41:50.0 ~ 42:36.0 | 이자가 자라는 채권 |
| B04 | 6:50.0 ~ 7:32.5 | 바깥에서 오는 힘 |
| B05 | 37:29.0 ~ 38:49.0 | 버핏이라면 |
| B06 | 34:39.0 ~ 35:45.0 | 왜 마이크로소프트인가 |
| B07 | 43:57.0 ~ 45:33.5 | 넷플릭스를 판 이유 |
| B08 | 24:35.0 ~ 25:20.5 | AI가 흔드는 회사 |
