# 채널 회차 제작

## 1. 채널 고르기 (README)
`python -m ytflow channels` 로 목록을 봅니다. 채널마다 `channels/<id>/README.md`·`channel.yaml`, 브랜드 라인은 `channels/brands.yaml`.
- **market:** 분석 주력. 매일 브리핑 영상은 만들지 않고, 일요일 주간 종합만 (`ch-market-daily`). 그 밖에 `ch-source-brief`·`ch-paper-column`·`ch-data-motion`·`ch-money-shorts`.
- **ai:** `ch-ai-guide`(롱폼)·`ch-ai-shorts`(쇼츠). **issues:** `ch-issues`·`ch-issues-daily`. 공통 규칙만 적용.
- **curiosity:** `ch-knowledge` — **11-29부터 중지.** 사용자가 재개를 말할 때까지 새 편·결정 요청을 하지 않습니다.
- 형식: 서술할 내용이 많은 분석 → 롱폼, 한 가지 안내 → 쇼츠. 형식이 다른 소재는 `channels/<id>/queue.md` 로.
- 사용자가 준 주제 목록은 제안입니다. 소스가 더 강한 주제가 먼저입니다(README).

## 2. 시작하기
```bash
python -m ytflow make --channel <id> --plan                  # 트렌드 → 소스 → 주제·형식까지 (D1)
python -m ytflow approve <프로젝트> topic --pick N && python -m ytflow run <프로젝트>
python -m ytflow make --channel <id> --topic "주제"
python -m ytflow make --channel <id> --from-text <조사글.md>   # 붙여 넣은 조사 글 → 사실 확인 → 원고 → 영상
```
롱폼 대부분은 `hybrid` 로 만들고 장면마다 연출을 고릅니다(`edit-plan` → `decide`, README).

## 3. 원고·대본 검수
- `01_research/article.md` 가 형식(`formats/longform.md`·`formats/shorts.md`)에 맞는지 보고, 대본은 `skills/video-script` 순서로 D2 까지.
- 고쳤다면 `python -m ytflow stage <프로젝트> script` 부터 다시.

## 4. 끝난 뒤
- `python -m ytflow check <프로젝트>` MUST 실패 0 → `preflight <프로젝트> --looked` → **D3**(시장은 업로드 직전 Fable 최종 검수 한 번).
- 제목 후보·썸네일 A/B/C 를 휴대폰 크기로 보고 **D4**(시장은 같은 Fable 최종 검수, 그 밖은 사용자) → `yt-pack` → `yt-publish <프로젝트> --at none --privacy private`. 예약은 사용자가 말할 때 `--update-meta --at`.
- 영상 보관: `python -m ytflow upload <프로젝트>` (Drive 보관을 요청받은 경우에만).
- `channels/<id>/episodes.md` 의 상태 칸을 '업로드 YYYY-MM-DD'로 고칩니다. `REPORT.md` 의 남은 일을 알리고, 기획 문서만 커밋합니다.
