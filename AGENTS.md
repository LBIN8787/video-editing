# AGENTS.md — ytflow (영상편집 자동화)

이 저장소는 **유튜브 영상 제작 워크플로우**를 코드와 문서로 담은 것입니다. 조사한 글을 **주제 → 대본 → 화면 → 영상 → 업로드**로 바꾸는 반복 제작 라인입니다.
Claude Code, Codex 등 어떤 코딩 에이전트든 이 파일과 `manual/README.md`, `skills/` 를 따라 **같은 절차로** 작업합니다.

## 채널 (`channels/brands.yaml`)
- **market** 시장 — 돈의 흐름을 알아 투자에서 이기고 싶다. 분석 주력, 일요일 주간 종합(매일 브리핑 영상 없음).
- **ai** — AI 를 더 잘 쓰고 싶다. 공통 규칙만.
- **issues** 시사 — 세상이 어떻게 돌아가는지 알고 싶다. 공통 규칙만.
- **curiosity** 호기심 — 궁금증을 풀고 싶다. **2026-11-29부터 중지**(사용자가 재개를 말할 때까지 새 편·결정 요청 없음).

## 가장 먼저 읽을 것
| 무엇 | 어디 | 효력 |
|---|---|---|
| **제작 매뉴얼 — 한 장** | `manual/README.md` (처음부터 끝까지) | 지금 효력 있는 기준 전부. 다른 문서와 부딪히면 이것이 이김 |
| 시장 분석 영상 화면 | `manual/templates/market-analysis.md` | 고정 템플릿. 바꿀 일이 생기면 `python -m ytflow manual-propose` 로 제안하고 사용자가 정함 |
| **화면 디자인 (색·글꼴·자막·장면 종류·3D)** | `DESIGN.md` | 화면 모양의 유일한 기준. **화면은 엔진(`python -m ytflow hybrid`)으로만 그림** (완료 조건: 성적표 `design-lock`·`preflight` 의 `engine_render` 통과) |
| 일하는 순서 | `skills/` (video-make · video-script · video-edit · channel-run · market-analysis-video · **video-done**) | 절차와 명령 |
| 조사 기록 | `docs/` | **효력 없음.** 근거·배경으로만 읽음 |
| 옛 매뉴얼 | 스냅샷 브랜치 `manual/vN` | 효력 없음. 코드·스타일 문서에 남은 옛 절 번호는 옛 근거일 뿐이고, 지금 기준은 위 문서를 이름으로 찾음 |

**작업 시작 전:** `git fetch origin` → 뒤처졌으면 `git merge origin/main`(안 하면 `check`·`hybrid`·`preflight` 가 멈춤) → `manual/README.md` → `DESIGN.md` → 렌더 전·업로드 전 `skills/video-done`(완료·성공 조건).
스킬은 `skills/` 가 원본입니다. `.claude/skills/`(Claude Code)와 `.agents/skills/`(Codex)는 `python scripts/sync_skills.py` 로 만든 복사본이므로 **원본만 고치고 동기화**합니다.

## 환경
```bash
pip install -r requirements.txt      # Python 3.10+, ffmpeg·node(Playwright) 필요
python scripts/install_tools.py      # 외부 편집 도구 고정 버전 (tools/external.json)
python -m ytflow --help
```
LLM 백엔드 (`config/pipeline.yaml` → `llm.backend`, 또는 `YTFLOW_LLM_BACKEND`):
| 값 | 언제 |
|---|---|
| `claude-cli` | Claude 구독(`claude` 로그인) |
| `codex-cli` | ChatGPT 구독(`codex login`) |
| `api` | 서버·자동 실행(`ANTHROPIC_API_KEY`, 사용량 과금) |
| `manual` | 에이전트가 대화 안에서 직접 판단 — `.llm/requests/` 를 읽고 `.llm/responses/` 에 답을 쓴 뒤 다시 실행 |

## 주요 명령
```bash
python -m ytflow make --channel <채널id> --plan          # 트렌드 → 소스 → 주제 후보 (D1)
python -m ytflow make --channel <채널id> [--topic "주제" | --from-text 조사글.md]
python -m ytflow channels | styles | recipes | status <프로젝트>
python -m ytflow validate <프로젝트>                      # 대본 점검
python -m ytflow check <프로젝트> [--upto G5]             # 체크리스트 (MUST 실패면 종료 코드 1)
python -m ytflow edit-plan <프로젝트> && python -m ytflow decide <프로젝트>   # 장면별 연출 결정 기록
python -m ytflow hybrid <프로젝트> [--skip-check "이유"]  # 렌더 (전에 check G5 자동, 실패면 멈춤)
python -m ytflow preflight <프로젝트> --looked            # 업로드 전 종합 검수 (겹침·자막 밀림·싱크)
python -m ytflow thumbnail <프로젝트> | yt-pack <프로젝트>  # 제목·썸네일 A/B/C, 설명란
python -m ytflow yt-publish <프로젝트> --at none --privacy private   # 비공개 업로드
python -m ytflow review <프로젝트> --pass | --reject "이유"           # 사용자 판정 기록
python -m ytflow feedback "사용자 원문"                    # 사용자 지적 기록
python -m ytflow manual-lock acquire|release              # 매뉴얼은 한 번에 한 명
python -m ytflow upload <프로젝트>                         # 완성 영상 보관 (Drive)
```

## 규칙 (모든 에이전트 공통)
- **사실:** 숫자와 발언은 출처로 확인된 것만 씁니다. '재확인 필요'인 것은 '확인 중' 또는 '가설'로 밝혀 씁니다. 종목은 사라·팔라 대신 무엇을 보면 되는지로 씁니다(완료 조건: 팩트시트에 문장마다 출처, 대본에 매수·매도 권유 문장 0).
- **소스:** YouTube 봇 확인이나 사이트 접근 차단이 뜨면 **그 자료는 거기서 멈추고** 임시 화면을 둔 뒤, 사용자 PC 에서 `rebuild` 하도록 보고에 적습니다(완료 조건: 보고에 막힌 주소와 `rebuild` 명령 한 줄).
- **디자인은 하나:** 어떤 에이전트(Claude·Codex 등)든 `DESIGN.md` 를 먼저 읽고, 화면은 엔진의 장면 종류로만 만듭니다. 엔진에 없는 그래픽이 필요하면 프로젝트 폴더에 그리지 말고 엔진에 공용 장면으로 추가합니다.
- **레퍼런스는 구조만:** 레퍼런스 채널에서는 구조와 기법만 가져오고, 대사·캐릭터·로고·썸네일은 이 채널 것으로 새로 만듭니다(완료 조건: 레퍼런스의 문장·그림을 그대로 옮긴 곳 0).
- **승인:** 최종 승인(주제·대본·영상·포장)은 사용자만 합니다. 작업이 끝나면 비공개로 올리고, 공개·예약은 사용자가 정합니다.
- **제목·썸네일:** 모든 영상은 제목 후보와 썸네일 A/B/C 를 함께 만들고, 업로드 전에 보여 주고 통과받습니다.
- **목소리:** 초안은 무료(edge·Gemini), 업로드 최종본은 영상 통과 뒤 ElevenLabs(직접 API). API 키는 채팅에 쓰지 않고 환경변수·네트워크 비밀값으로.
- **결과 확인:** 렌더 뒤 프레임을 뽑아 직접 보고(`skills/video-edit`), `preflight` 를 통과시키고, `REPORT.md` 의 남은 일을 사용자에게 알립니다.
- **커밋 대상:** 커밋하는 것은 기획 문서(md/json/csv/yaml)입니다. 미디어(mp4/wav/png/jpg)·타 채널 자막·`styles/**/work/`·`.llm/` 은 Drive·로컬에 둡니다(완료 조건: 커밋에 미디어 파일 0). main 에는 통과되어 올릴 영상(과 그 세션의 코드·매뉴얼 변경)만 합칩니다.
- **저장 위치:** 내려받은 자료·캡처·완성 영상 같은 **파일은 Google Drive**(`YTFLOW_DRIVE`, 예: `G:\내 드라이브\ytflow`)에 둡니다. C 드라이브에는 git 저장소·가상환경·설치 도구만 둡니다.
- **외부 도구:** 버전은 `tools/external.json` 에 고정합니다.
- **스키마:** 에이전트가 직접 쓰는 JSON 은 `schemas/*.schema.json` 을 따릅니다.
- **보고:** 사용자에게 하는 보고·질문은 한국어로 합니다.

## 폴더
| 경로 | 내용 |
|---|---|
| `manual/` | `README.md`(매뉴얼 한 장), `templates/market-analysis.md`, `feedback.yaml`·`contradictions.yaml`(기록) |
| `skills/` | 에이전트용 절차서 (원본) |
| `channels/` | 운영 채널: `channel.yaml`, `README.md`, `episodes.md` |
| `styles/` · `skins/` | 편집 스타일(연출 문법) · 그래픽 스킨(색·글꼴·배경) |
| `ytflow/` | 파이프라인 코드 (`stages/` 단계별, `stages/gate.py` 최신 main 확인) |
| `prompts/` · `config/` · `schemas/` | LLM 지시문 · 설정 · JSON 스키마 |
| `projects/` | 영상별 작업 폴더 (기획 문서만 버전 관리) |
| `docs/` | 조사 기록 (효력 없음) |
