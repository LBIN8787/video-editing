# HANDOFF — AI 병목 편 그래픽판 다시 만들기 (2026-12-04)

## 지금 상태
- A 카드판 `projects/20261203-market-deep-ai-bottleneck` 843초 완성(무료 목소리), D4 대기. versus 아이콘·빨간 테두리 고침.
- B 그래픽판(이 폴더) 1차: 설명 6장면(#4 공장 · #10 광통신 · #13 메모리 · #16 터빈 줄 · #17 세 이유 · #23 돌아가는 길)을 OpenCV 2D·등각 그림으로. `scripts/deep_20261203_ai_bottleneck/gfx.py`·`make_b.py`·`timing.py`, 대조 `02_script/COMPARE_AB.md`.
- **사용자 판정 (원문): "그래픽의 방향성은 괜찮은데 그래픽 자체의 컨셉이나 퀄리티가 만족스럽지 못합니다"** — 방향(설명은 그래픽 + 작은 뜻 카드, 템플릿 §2-2)은 통과, 컨셉·품질은 기각.

## 사용자 결정 (2026-12-04 원문: "장면별로 섞으시고 새 세션에서 시작하세요 목소리는 무료로 일단 진행하세요 썸네일과 제목은 샤 세션에서 결정할게요")
- **장면별로 섞기:** 이해시키는 장면은 새 그래픽, 지도처럼 볼 정보는 카드(템플릿 §2-2). 최종본은 A 와 B 를 장면별로 고른 한 판.
- **목소리:** 무료(edge) 그대로 진행.
- **제목·썸네일:** 새 세션에서 사용자가 결정 — 후보는 A 의 `05_edit/packaging.md`, 썸네일 `05_edit/thumbnail_*.png`(make_thumbs.py).

## 1차가 모자란 곳 (직접 진단 — manual/15 §4, docs/68 E1~E8 기준)
1. 컨셉: 장면마다 새 아이콘(lucide)·도형 → 'PPT 도형'(05 §0-8). 주인공 사물이 이어지지 않음(E2) — 공장 그림은 #4 에서 끝나고 뒤 장면과 무관.
2. 질감: 빛·그림자·림라이트·재질·깊이 없음, 어두운 빈 바닥에 작은 물건(화면의 절반이 빔).
3. 움직임: 나타나기·막대 늘이기뿐, 카메라 없음 — 대사의 동사를 사물이 연기하지 않음(E6). 줄은 회색 알약 120개(터빈으로 안 읽힘).
4. 글자: 이름표가 많고 크기 단계가 많음.
5. 절차: 레퍼런스 조사·프레임 분해(15 §2~3)를 건너뛰고 바로 그림.

## 다음에 할 일 (manual/15 절차)
1. `python -m ytflow vislab new ai-factory --need "AI 데이터센터를 하나의 공장으로 보고, 네 칸(칩·메모리·광·전력)이 어디서 왜 막히는지 그 공장 위에서 본다" --type structure --project projects/20261203-market-deep-ai-bottleneck-gfx --scene 4` (lab/ai-factory 브랜치)
2. 레퍼런스: sources.yaml structure·flow·scale(Branch Education, Animagraffs, Kurzgesagt, Wendover, Bloomberg) — 사용자 PC 의 Chrome(프리미엄)으로 정지·찍기, 내려받지 않음. 분해표.
3. 컨셉 제안: **한 공장 디오라마(3D, cutaway3d 엔진·같은 색 약속 금색=전기·청록=빛)를 영상 내내 주인공으로** — #4 에서 짓고, 장마다 그 칸으로 카메라가 들어감(칩 기계 → HBM 작업대 → 빛 컨베이어 → 공장 밖 변전소·터빈 줄 → 옆에 놓는 자가 발전기). 시계는 그 칸 위에 붙임.
4. 시안 한 장면 먼저(권장 #16 터빈 줄 + #23 돌아가는 길 — 결론 칸) → 1차 검수표(15 §4) → 사용자에게 레퍼런스 대 우리 프레임으로 보임 → 통과 뒤 나머지.
5. 렌더: 바뀐 장면만(`hb_*.sig` 캐시, B 폴더에 A 장면 복사돼 있음). `YTFLOW_TTS=edge`, PATH 에 yt-dlp·edge-tts Scripts 폴더.

## 지키는 것
- 대본·음성은 그대로(D2 통과본). 사실: '개념 재현' 라벨, 확인 안 된 비례 없음, 전망은 점선.
- 미디어 커밋 금지. 매뉴얼 수정 없음(필요하면 제안함). main 은 업로드 예정 판만.
- 남은 결정(사용자): A/B/섞기, 제목(추천 1번), 썸네일 A/B/C, 목소리(무료 vs ElevenLabs).

## 진행 (2026-12-04 새 세션, 브랜치 lab/ai-factory)
- `vislab new ai-factory` (styles/lab/ai-factory: brief·refs·breakdown·qa). sources.yaml 의 따옴표 없는 콜론 때문에 vislab 이 죽던 것 고침.
- 레퍼런스: Bloomberg Primer 전력망 편(탁상 미니어처·금색 터빈 하나) · Branch Education GPU 편(개수로 규모·계수기). Wendover 는 실사 위주라 제외. 사용자 Chrome 에서 정지·찍기(로컬 저장은 Chrome 이 막아 화면 찍기로), 캡처는 Drive `refs/lab/ai-factory/`.
- 세트 `styles/lab/ai-factory/set/factory.html`(three.js 0.170, tools/hyperframes 고정본) + 렌더 `scripts/deep_20261203_ai_bottleneck/factory3d.py`(Chrome GPU, #16 약 100초). 샷 queue(#16)·detour(#23).
- 시안 검수 페이지(사용자 판정 대기): https://claude.ai/artifact/F9xwqNRunMVHEEpGGpHaYN · 렌더 Drive `refs/lab/ai-factory/ours/`.
- 렌더 재료(목소리·hb_*.mp4)는 worktree `focused-cohen-ec9ffa` 의 프로젝트 폴더에 있음 — 최종 렌더는 거기서(또는 연결해서).
- 남은 일: 판정 → 통과면 #4(공장 짓기·칸 소개)·#10·#13·#17 을 같은 세트에 → 섞은 최종판 → 제목·썸네일 결정.
- (12-04 저녁) 사용자 통과("네 그대로 만들어주세요") → 같은 세트로 #4·#10·#13·#17 제작, 섞은 최종판 843초 렌더(focused-cohen 작업 폴더의 재료로, 바뀐 6장면만). overlap 0 · sync-qa 통과. 결정 페이지 https://claude.ai/artifact/QRgZ6W75eassfsYLSrqXCm — D4·제목·썸네일 사용자 결정 대기. 통과 뒤: 비공개 업로드 → Drive 보관 → main 합치기(manual/feedback.yaml 은 잠금 잡고 같이).
