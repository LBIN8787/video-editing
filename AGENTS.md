# AGENTS.md — ytflow (영상편집 자동화)

이 저장소는 **유튜브 영상 제작 워크플로우**를 코드와 문서로 담은 것입니다. 조사한 글을 **주제 → 대본 → 화면 → 영상 → 업로드**로 바꾸는 반복 제작 라인입니다.
Claude Code, Codex 등 어떤 코딩 에이전트든 이 파일과 `manual/README.md`, `skills/` 를 따라 같은 완료 기준으로 작업합니다.

## 채널 (`channels/brands.yaml`)
- **market** 시장 — 돈의 흐름을 알아 투자에서 이기고 싶다. 분석 주력, 일요일 주간 종합(매일 브리핑 영상 없음). **제작은 워크플로 랩 그래프 하나**(`python -m orchestration.market_episode`, 아래 표 첫 줄보다 우선) — 이 저장소는 포장·업로드만.
- **ai** — AI 를 더 잘 쓰고 싶다. 공통 규칙만.
- **issues** 시사 — 세상이 어떻게 돌아가는지 알고 싶다. 공통 규칙만.
- **curiosity** 호기심 — 궁금증을 풀고 싶다. **2026-11-29부터 중지**(사용자가 재개를 말할 때까지 새 편·결정 요청 없음).

## 작업에 따라 참조할 기준
| 무엇 | 어디 | 효력 |
|---|---|---|
| **제작 매뉴얼 — 한 장** | `manual/README.md` | 지금 효력 있는 기준 전부(시장 채널은 아래 줄이 먼저). 다른 문서와 부딪히면 이것이 이김 |
| **시장 채널** | 랩 [docs/market-episode.md](https://github.com/LBIN8787/video-workflow-lab/blob/main/docs/market-episode.md) · `shared/` | 시장 채널은 랩이 기준. 이 저장소 문서와 다르면 랩이 이김 |
| 시장 분석 영상 화면 | `manual/templates/market-analysis.md` | 고정 템플릿(랩에 없는 것만). 세션이 바꾸지 않음 |
| **화면 디자인 (색·글꼴·자막·장면 종류·3D)** | `DESIGN.md` | 시장 밖 채널에 고정. **화면은 엔진(`python -m ytflow hybrid`)으로만 그림** — PIL·자체 HTML·three.js·ffmpeg 덧대기 금지, `preflight` 가 막음 |
| 작업별 안내 | `skills/` (video-make · video-script · video-edit · channel-run · market-analysis-video · **video-done**) | 절차와 명령 |
| 조사 기록 | `docs/` | **효력 없음.** 근거·배경으로만 읽음 |
| 옛 매뉴얼 | 브랜치 `manual/v183` | 효력 없음. 코드·스타일 문서의 옛 절 번호(`manual/README.md` 등)는 옛 근거를 가리킬 뿐 |

현재 사용자 지시가 스킬·이전 기억보다 우선합니다. 제작·제출 전에는 최신 기준과 로컬 변경을 확인합니다. 보호된 작업은 최신성 검사와 편집 잠금을 지키고, 충돌 시 기존 작업을 보존합니다. 대본은 시장 포맷, 화면은 디자인, 렌더·업로드는 해당 완료 조건을 확인합니다. 모델은 판단 난이도와 역할에 따라 config/models.yaml에서 고릅니다.
**반복 작업:** 랩 `operations/README.md`에서 작업을 찾아 완료 조건을 채우고, 결과가 양식 검사를 통과하면 끝납니다.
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
python -m ytflow upload <프로젝트>                         # 사용자가 요청한 경우만 Drive에 보관
```

## 규칙 (모든 에이전트 공통)
- **사실:** 숫자와 발언은 출처로 확인된 것만 씁니다. '재확인 필요'는 단정하지 않습니다. 투자 권유 표현은 금지합니다.
- **소스:** YouTube 봇 확인이나 사이트 접근 차단을 **우회하지 않습니다.** 막히면 임시 화면을 두고 사용자 PC 에서 `rebuild` 하게 안내합니다.
- **디자인은 하나:** 화면을 설계하거나 수정할 때 `DESIGN.md` 를 먼저 읽고, 화면은 엔진의 장면 종류로만 만듭니다. 엔진에 없는 그래픽이 필요하면 프로젝트 폴더에 그리지 말고 엔진에 공용 장면으로 추가합니다.
- **복제 금지:** 레퍼런스 채널의 대사·고유 캐릭터·로고·썸네일을 복제하지 않고 구조와 기법만 가져옵니다.
- **승인** 시장 분석은 Opus 5.6 독립 검수 후 지정된 비공개 업로드까지 진행합니다. 검수 주체와 판정 원문을 기록합니다. 다른 채널의 기존 승인 절차는 유지합니다. 공개·예약과 최종 채택은 사용자 결정입니다.
- **제목·썸네일** 후보와 썸네일 A/B/C를 비공개 검토용으로 제시합니다. 공개·예약 전에는 사용자 승인을 확인합니다.
- **목소리:** 초안은 무료(edge·Gemini), 공개·예약할 최종본은 사용자가 영상을 통과시킨 뒤 ElevenLabs(직접 API). API 키는 채팅에 쓰지 않고 환경변수·네트워크 비밀값으로.
- **결과 확인:** 렌더 뒤 프레임을 뽑아 직접 보고(`skills/video-edit`), `preflight` 를 통과시키고, `REPORT.md` 의 남은 일을 사용자에게 알립니다.
- **커밋 대상:** 기획 문서(md/json/csv/yaml)는 커밋하고, 미디어(mp4/wav/png/jpg)·타 채널 자막·`styles/**/work/`·`.llm/` 은 커밋하지 않습니다. main 에는 통과되어 올릴 영상(과 그 세션의 코드·매뉴얼 변경)만 합칩니다.
- **저장 위치** 기존 D·E 프로젝트를 사용합니다. 새 작업과 재생성 가능한 대용량 파일은 E:/CodexWork의 작업별 폴더에 둡니다. 원본을 보존하고 Drive 보관은 요청된 경우에만 진행합니다.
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
