---
kind: tool
project: null
from_branch: claude/wonderful-brahmagupta-ufxm23
date: 20261222-081542
source: 편집 레이더 2026-12-21
status: new
---
techniques.yaml 후보: event-pin '시세 선 위 사건 핀' — group 그래프, status candidate. plain: 시세 선이 그려지다 날짜에 닿으면 핀·짧은 이름표가 찍혀 경과가 선 위에 차례로 쌓임. use_when: 대본이 날짜+사건+가격 반응을 두 번 이상 이을 때. caution: 핀 글자 4~6자, 상자는 말하는 핀 하나만, 시장 카메라 고정. how: chart 장면에 events[{date,label}] + 선 진행에 맞춘 D.marker. tools: susielu/d3-annotation Apache-2.0(2026-12-21 확인). related: chart, afterline, draw-on. 상세: inbox/edit-radar/2026-12-21-시장-설명원리.md 카드 1
