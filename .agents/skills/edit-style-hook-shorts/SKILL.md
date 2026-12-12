---
name: edit-style-hook-shorts
description: 훅 쇼츠 스타일(얼굴 없이 — AI 목소리 + 저장소·문서 캡처·화면 녹화를 꽉 채운 세로 화면, 첫 3초 훅 제목, 말하는 순간 바뀌는 큰 자막, 말에 맞춰 튀어나오는 카드·숫자·명령어, 박자 사이 0.12초의 빠른 리듬)로 AI·시장 쇼츠를 만든다.
---
# 훅 쇼츠 (`styles/recipes/hook-shorts.yaml`, `python -m ytflow hookshort <프로젝트>`)
1. 사실 확인 → `01_research/factsheet.md` (숫자·명령어는 화면에서 확인한 것만, 기준 날짜).
2. 화면 준비: 공개 페이지 캡처(Playwright, 세로 900×1600 @1.5) 또는 화면 녹화를 `04_assets/footage/`.
3. `02_script/hookshort.json`: brand, hook(lines·hl·logo·dur), keywords, scenes[media(file·pos·zoom), beats(say, insert: cards|number|code)], source.
   - 박자 하나 = 한 문장(12~20자 덩어리 1~2개). 같은 화면이 이어지면 자동으로 번갈아 확대.
   - 카드는 박자 2개에 하나 정도. 훅은 3초, 강조 낱말 하나.
4. 렌더 → 프레임 확인(완료 조건: 자막이 한 줄이고 화면 끝과 떨어져 있음, 카드와 자막이 겹친 프레임이 0).

5. **모션 무대:** 말한 것이 그 순간 화면에 생겨야 할 때(README) 박자에 `motion` — 낱말 `t` 를 말하는 순간 folder·file·gear·icon·arrow·count·type·check·pulse·out (docs). `motion` 은 말한 것이 그 순간 생겨야 하는 박자에만 붙입니다(완료 조건: `motion` 이 붙은 박자마다 그 순간 말하는 낱말 `t` 가 있음). 사물 가운데 y 는 자막(1330) 위.
