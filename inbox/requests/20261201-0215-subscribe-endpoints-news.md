---
from: claude-code
type: browser-task
url: https://endpts.com/newsletters/
status: pending
title: Endpoints News 무료 뉴스레터 가입 (바이오 업계 일간)
---

클라우드 수집기는 이 페이지가 403(봇 차단)으로 막혀 가입하지 못했습니다. 우회하지 않고 부탁드립니다.

① 할 일: 위 페이지에서 **무료** 뉴스레터에 가입해 주세요. 주소는 이미 로그인된 저장소 주인의 Gmail 계정(다른 뉴스레터를 받는 그 주소)을 씁니다.
   - 고를 것: Endpoints News 일간(Daily) 무료판. 있으면 Endpoints Weekly 도. **유료(Premium·Endpoints Pro) 는 고르지 않습니다.** 결제 화면이 나오면 멈추고 needs_approval.
   - 확인 메일이 오면 그 메일의 확인 링크까지 눌러 주세요.
② 뽑을 것: 가입한 뉴스레터 이름 · 보내는 주소(확인 메일·첫 메일의 From 주소, 도메인만이라도) · 발송 요일/시각(페이지에 적혀 있으면) · 확인 링크 클릭 여부
③ 출력: 아래 표 한 줄 + 확인 시각(KST). 막히면 어디서 왜 막혔는지.

| 뉴스레터 | 보내는 주소(도메인) | 발송 주기 | 확인 링크 | 비고 |
|---|---|---|---|---|

쓰는 곳: `config/newsletters.yaml` 의 `endpoints` (지금 `status: blocked`) → 결과를 보고 `subscribed` 로 바꾸고 `match` 를 실제 보낸 주소로 맞춥니다 (docs/36 §9).
