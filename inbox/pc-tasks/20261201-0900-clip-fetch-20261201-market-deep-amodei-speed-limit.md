---
from: claude-code (PC 심층 제작 작업)
type: clip-fetch
project: 20261201-market-deep-amodei-speed-limit
status: pending
note: 12-01 08:30 PC 에서 yt-dlp 가 유튜브 봇 확인에 막힘, 크롬·엣지 쿠키 DB 는 브라우저가 켜져 있어 잠김 → 우회하지 않고 녹취록 원문으로 #21 을 만들어 렌더함
---

브라우저를 닫은 때(또는 `YTFLOW_CLIP_COOKIES=chrome`) 아래 구간을 받아, #21 versus 를 두 사람의 bite 로 바꿔 다시 렌더합니다.
구간은 녹취록 절 기준의 대략 위치 — 받아쓰기로 문장 시작·끝을 맞춰 자릅니다.

```
git pull
python -m yt_dlp --cookies-from-browser chrome -f "b[ext=mp4][height<=720]" --download-sections "*00:00:40-00:02:20" -o "%TEMP%/amodei/TbKkN1cesTo.%(ext)s" https://www.youtube.com/watch?v=TbKkN1cesTo
# 받아쓰기(faster-whisper small.en) → 코코타일로 "slightly more likely than not in 2027" · 에르딜 "10-20% likely … next three years" 문장 위치
# scripts/deep_20261201_amodei/make.py 의 #21 을 bite 두 장면으로 바꾸고 → python -m ytflow hybrid 20261201-market-deep-amodei-speed-limit (바뀐 장면만)
```

| 원본 | 누구 | 주소 | 구간(대략) | 쓰는 장면 |
|---|---|---|---|---|
| dw_koko | 대니얼 코코타일로 | https://www.youtube.com/watch?v=TbKkN1cesTo | ?t≈100~130초 | 장면 [21] |
| dw_erdil | 에게 에르딜 | https://www.youtube.com/watch?v=TbKkN1cesTo | ?t≈55~85초 | 장면 [21] |
