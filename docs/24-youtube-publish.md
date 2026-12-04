# 24. 유튜브 올리기·관리 자동화 (2026-11-13)

> 사용자 요청: "유튜브 관리까지 — 업로드랑 설정, 더보기(설명란) 세팅 등등".
> 방법: **공식 YouTube Data API v3** (`ytflow/stages/ytpublish.py`). 브라우저 자동 조작(Studio 화면을 로봇이 누르기)은 쓰지 않는다 — 화면이 바뀌면 깨지고 약관상 위험.

## 0. 무엇이 자동인가
| 항목 | 자동 | 어디서 정함 |
|---|---|---|
| 영상 업로드 | ✅ | `05_edit/final.mp4` (GitHub Release 에서 받음) |
| 제목 | ✅ 1번 후보 | `05_edit/youtube.md` (yt-pack) |
| 설명란(더보기): 요약·기준 시각·챕터·출처·면책·해시태그 | ✅ | `youtube.md` 설명란 블록 |
| 태그 | ✅ | `youtube.md` 태그 |
| 카테고리·언어·아동용 아님·라이선스·퍼가기·통계 공개 | ✅ | `channels/ch-market-daily/channel.yaml` → `youtube:` |
| 공개 예약 (평일 08:30 KST — 2026-11-19 변경, 지났으면 바로 공개) | ✅ | `youtube.publish_time` 또는 `--at` |
| 썸네일 | ✅ 한 장(A) | `--thumb A|B|C` · **채널 전화 인증 필요** |
| 자막(한국어 트랙) | ✅ | `subs.ass` → SRT |
| 재생목록 (아침 브리핑/심층/주간/주말 분석, 없으면 만듦) | ✅ | `youtube.playlists` |
| '변경되거나 합성된 콘텐츠' 고지 | ✅ (기본 '아니요') | `youtube.synthetic_media` |
| 결과 기록 (영상 주소·Studio 주소·한 일·경고) | ✅ | `05_edit/youtube_publish.json` (main 에 자동 커밋) |
| 썸네일 테스트 및 비교(A/B/C) · 댓글 고정 · 최종 화면·카드 · 수익 창출 | ❌ API 미지원 | Studio 에서 (1~2분) |

## 1. 한 번만 하는 준비 (사용자 PC, 약 15분)
1. **구글 클라우드 프로젝트** — https://console.cloud.google.com → 새 프로젝트 (예: `ytflow`).
2. **API 켜기** — 'API 및 서비스 → 라이브러리' → **YouTube Data API v3** → 사용.
3. **OAuth 동의 화면** — 외부(External) · 앱 이름 `ytflow` · 내 이메일 → 범위는 건너뛰어도 됨 → **테스트 사용자에 내 구글 계정 추가**.
   그다음 **'앱 게시(In production)'** 로 바꾼다 — 테스트 상태로 두면 권한이 **7일마다 만료**된다. (확인되지 않은 앱 경고는 나 혼자 쓰므로 '계속' 누르면 됨)
4. **사용자 인증 정보** — 'OAuth 클라이언트 ID 만들기' → 유형 **데스크톱 앱** → JSON 내려받기 → `D:\ytflow\video-editing\client_secret.json` (커밋 안 됨, .gitignore).
5. **권한 받기** — PC 에서 (gh CLI 로그인돼 있어야 함: `gh auth login`):
   ```bash
   cd D:\ytflow\video-editing
   python scripts/youtube_auth.py client_secret.json --to-github
   ```
   브라우저가 열리면 이미 로그인된 계정 → **채널 '이어읽는시장'(브랜드 계정)을 고른다** → 허용.
   끝에 "권한을 준 채널: 이어읽는시장" 이 나오면 성공 — 토큰은 화면·채팅에 나오지 않고 GitHub 저장소 비밀값 3개(YT_CLIENT_ID · YT_CLIENT_SECRET · YT_REFRESH_TOKEN)로 바로 들어간다.
6. **API 감사(audit) 신청** — ⚠ 확인 안 된 API 프로젝트로 올린 영상은 **비공개로 잠긴다**(유튜브 정책, 2020-07 이후 만든 프로젝트). 
   YouTube API Services 감사 양식(https://support.google.com/youtube/contact/yt_api_form)으로 '내 채널에 내 영상을 올리는 개인용 도구' 라고 신청. 통과 전까지는:
   업로드·설명란·자막·재생목록은 자동으로 되고, **공개 전환만 Studio 에서 손으로**(또는 통과 뒤 자동).

### 1-1. 채널이 여럿일 때 (2026-11-21)
채널(브랜드 계정)마다 토큰이 따로입니다. `channel.yaml` 의 `youtube.credentials`(예: `knowledge` = 호기심 '한겹 더 보면')가 어느 권한을 쓸지 정합니다.
```bash
python scripts/youtube_auth.py client_secret.json --name knowledge --to-github   # 브라우저에서 '한겹 더 보면' 고르고 허용
python -m ytflow yt-publish <프로젝트> --via here    # 이 PC 에서 바로 (원본 그대로, 100MB 압축 없음)
```
권한은 PC 의 `%YTFLOW_SECRETS%\youtube_<이름>.json`(이 PC: `E:\ytflow-local\.secrets`, 커밋 안 됨)과 GitHub 비밀값 `YT_*_<이름>` 두 곳에 저장됩니다.

## 2. 매일 쓰는 법
```bash
python -m ytflow upload <프로젝트>                 # 영상 → GitHub Release (기존)
python -m ytflow yt-publish <프로젝트> --dry-run    # 무엇을 올릴지 미리 보기 (제목·공개 상태·예약 시각·재생목록)
python -m ytflow yt-publish <프로젝트>              # GitHub Actions 가 올림 → 몇 분 뒤 05_edit/youtube_publish.json
python -m ytflow yt-publish <프로젝트> --at 2026-11-17T10:00 --thumb B   # 시각·썸네일 지정
python -m ytflow yt-publish <프로젝트> --update-meta   # 이미 올린 영상의 제목·설명란·태그를 youtube.md(제목 1번)로 다시 맞춤
python -m ytflow yt-publish <프로젝트> --update-meta --privacy unlisted   # 공개 상태 바꾸기 (public·unlisted·private)
```
- 같은 프로젝트를 두 번 올리지 않는다(`youtube_publish.json` 에 video_id 가 있으면 멈춤).
- 썸네일이 거절되면(전화 인증 안 된 채널) 영상은 그대로 두고 `warnings` 에 남긴다.
- 자동 제작 일정(매일 07:00, manual/09 §1)도 마지막에 이 명령을 부른다.

### 2-1. 이어 보기 — 관련 영상에 뜨게 (2026-12-04 사용자: "1편이나 구리편 등등 나중에 업로드 할 때 연관동영상에 뜨도록 해주세요")
유튜브 '관련 영상'은 알고리즘이 정해서 직접 지정할 수 없다. 같은 묶음 편끼리 거는 신호 셋:
1. **설명란 `📺 이어 보기`** — `channels/<채널>/series.yaml` 에 같은 묶음 편을 적으면 `yt-pack` 이 설명란 첫 단락 뒤에 넣는다. 새 편을 올리면 `yt-publish` 가 그 주소를 series.yaml 에 적고, 이미 올린 편들은 `python -m ytflow series-sync <묶음 id>` 로 한 번에 맞춘다(설명란의 그 단락만 바꿈).
2. **같은 재생목록** — 묶음의 `playlist`. 비공개 검토 중에는 넣지 않고(공개 목록으로 남에게 보임), `--update-meta --at …`(예약) 또는 `--privacy public` 으로 바꿀 때 자동으로 넣는다.
3. **최종 화면·카드** — YouTube Data API 에 없다. 공개 전에 스튜디오에서 사람 손으로: 최종 화면 '동영상 → 특정 동영상'에 같은 묶음의 다음 편, 카드는 영상이 앞 편을 언급하는 시각에.

## 3. 목소리 (같은 날 정함)
- 채널 목소리는 `channel.yaml` 의 `tts`(Teo, ElevenLabs)를 렌더가 바로 쓴다. 키는 클라우드 환경의 네트워크 비밀값(api.elevenlabs.io, `xi-api-key`).
- 키가 안 먹거나 크레딧이 없으면 **영상은 멈추지 않고 edge 초안 목소리로** 만들고 로그에 남긴다 — 그 날은 올리기 전에 확인.
- 강제로 초안 목소리: `YTFLOW_TTS=edge python -m ytflow hybrid <프로젝트>`.

## 4. 첫 시험 (2026-11-13)
- 11/13 브리핑을 **비공개**로 올림 → https://youtu.be/R-iAk3UtERQ : 업로드·제목·설명란·태그·카테고리·한국어 자막 ✅, 재생목록은 유튜브 일시 오류(409) → `--resume` 으로 다시 ✅.
- **썸네일 403** ("doesn't have permissions to upload and set custom video thumbnails") — 채널 **전화 인증**(https://www.youtube.com/verify)이 안 돼 있으면 맞춤 썸네일을 못 씀. 인증 뒤 `python -m ytflow yt-publish <프로젝트> --resume` 으로 썸네일만 다시.
- 일시 오류(409·5xx)는 3번까지 자동 재시도. 빠진 단계만 다시: `--resume`.
