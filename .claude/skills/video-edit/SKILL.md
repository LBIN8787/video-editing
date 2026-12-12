---
name: video-edit
description: 대본과 소스로 음성(TTS/녹음), 장면 화면(카드·애니메이션), 자막(2단·상자형), 가편집 영상을 만들고 프레임을 뽑아 품질을 점검한다. 편집 스타일(styles/<id>)의 렌더러와 설정을 적용한다.
---

# 편집·렌더·검수 (S5–S6)

## 0. 시작 전에 (매번)
1. `git fetch origin` → 뒤처졌으면 `git merge origin/main`.
2. **`manual/README.md` 를 처음부터 끝까지 읽습니다**(한 장). 화면은 README 의 '화면' 규칙, 운영은 '목소리·권리·운영' 규칙을 봅니다.
3. 시장이면 `manual/templates/market-analysis.md` 를 읽습니다(잠금 표).
4. **`DESIGN.md` 를 읽습니다 — 화면은 엔진(`python -m ytflow hybrid`)으로만 만들고, 없는 그래픽은 엔진에 공용 장면으로 더합니다**(완료 조건: `preflight` engine_render 통과). 엔진이 남긴 표시와 완성본이 다르면 `preflight` 가 업로드를 막습니다.
5. **렌더 전에 `skills/video-done` 의 해당 단계 조건을 확인합니다.** 렌더는 대본이 D2 를 통과한 뒤에 시작합니다(완료 조건: `user-ok D2` 기록이 있음 — 없으면 `hybrid` 가 멈춤).

## 1. 렌더
- 연출 결정 먼저: `python -m ytflow edit-plan <프로젝트>` → `python -m ytflow decide <프로젝트>` (장면마다 의도·근거·문제·보완·체크, README).
- 롱폼(대부분): `YTFLOW_TTS=edge python -m ytflow hybrid <프로젝트>` — 렌더 전에 `check --upto G5` 를 스스로 돌리고 MUST 실패면 멈춥니다. 건너뛰기는 사용자가 허락했을 때만 `--skip-check "이유"`.
- 옛 단계식(카드 스타일):
```bash
python -m ytflow stage <프로젝트> voice       # 무료 TTS(edge) 또는 03_voice/scene_XXX.wav
python -m ytflow stage <프로젝트> assets      # 스타일 렌더러로 장면 화면
python -m ytflow stage <프로젝트> subtitles   # subs.ass(번인)·subs.srt·chapters.json
python -m ytflow stage <프로젝트> assemble    # draft.mp4 → 마스터링 final.mp4(−14 LUFS)
```
- **목소리:** 무료(edge·Gemini) 먼저. ElevenLabs 는 영상 통과 뒤 직접 API 로만 부르고(MCP 도구 대신), 더빙 여부는 파일 44.1kHz 로 확인.
- **배경음:** 배경음 트랙은 비워 둡니다(완료 조건: 렌더 설정에 배경음 파일이 없음). 넣을지는 사용자가 완성본을 보고 정합니다.
- **고칠 때:** 바뀐 장면만 `YTFLOW_ONLY=<번호>` 로 렌더하고 구간을 교체합니다. 렌더 뒤 새로 만든 장면을 파일 시각으로 확인해 보고합니다. **지적한 것만** 고칩니다.

## 2. 검수 (반드시 직접 봄)
1. **3초 간격 프레임**을 뽑아 장면별로 봅니다: `ffmpeg -ss <초> -i 05_edit/final.mp4 -frames:v 1 -vf scale=640:-1 frame.png`
2. 확인할 것:
   - 글자 겹침·잘림·상자 밖으로 삐져나옴, 빠진 글자(□), 자막이 화면 요소를 가림 
   - 말하는 순간 내용이 생기는가 — 한꺼번에 놓이거나 오래 멈춘 화면이 없는가 
   - 자막 문장을 화면에 다시 쓰지 않았나, 강조 남용 없나 
   - 사족: 구석 꼬리표·출처 상자·메타 설명·앞 편 언급 
   - 화면 글자·숫자·제목·설명란이 대본 기준본·팩트시트와 맞나 — 근거·비약·괴리·착각. 못 본 항목은 '⚠️ 미검수'로 보고
3. `python -m ytflow sync-qa <프로젝트>` → `python -m ytflow preflight <프로젝트> --looked` (겹침·자막 밀림·싱크·대본 검사, 실패면 업로드 불가) → **D3 통과**(시장 분석은 업로드 직전 Fable 최종 검수, 그 밖은 사용자).

## 3. 길이
분량은 내용으로 정합니다(완료 조건: 늘리려고 되풀이한 문장과 줄이려고 뺀 근거가 0). 시장 분석의 길이 조건은 `skills/video-done` 의 렌더 전 표(`runtime-min`)를 따릅니다.
