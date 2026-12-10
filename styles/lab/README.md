# styles/lab — 시각 연구소

필요한 3D·모션그래픽을 레퍼런스로 개발하고, 사용자가 통과시킨 것만 쌓는 곳. 절차·기준은 옛 `manual/15-visual-lab.md`(브랜치 manual/v183) — 지금 화면 기준은 [`DESIGN.md`](../../DESIGN.md).

| 파일 | 무엇 |
|---|---|
| `registry.yaml` | 개발한 것 전부와 상태(research → build → user-review → approved / rework), 언제 쓰나 |
| `sources.yaml` | 이해 종류별 레퍼런스 출처·볼 것·검색어 |
| `_template/` | 새 개발 폴더 틀 (brief·refs·breakdown·qa) |
| `<id>/` | 개발 하나 — 메모·레퍼런스·분해표·1차 검수 (글만, 캡처·렌더는 Drive `refs/lab/<id>/`) |

```powershell
python -m ytflow vislab list
python -m ytflow vislab new <id> --need "시청자가 이해해야 할 것" --type structure --project <프로젝트> --scene <번호>
python -m ytflow vislab frames <id> <영상 파일 또는 캡처 폴더> --ref <이름>
python -m ytflow vislab review <id> --ours <우리 렌더 mp4>
python -m ytflow vislab pass <id> --note "사용자 원문"
python -m ytflow vislab reject <id> "사용자 원문"
```
통과 전 작업은 `lab/<id>` 브랜치에만. 통과하면 main 에 합칩니다.
