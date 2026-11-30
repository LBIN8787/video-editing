---
from: claude-code
type: browser-task
url: https://www.fiercebiotech.com/newsletters
status: pending
title: Fierce Biotech 무료 뉴스레터 가입 (바이오·제약 업계 일간)
---

클라우드 수집기는 Fierce Biotech·Fierce Pharma 사이트(RSS·가입 페이지)가 403(봇 차단)으로 막혀 가입하지 못했습니다. 우회하지 않고 부탁드립니다.

① 할 일: 위 페이지에서 **무료** 뉴스레터에 가입해 주세요. 주소는 이미 로그인된 저장소 주인의 Gmail 계정(다른 뉴스레터를 받는 그 주소)을 씁니다.
   - 고를 것: **Fierce Biotech** 일간 1개 + 같은 양식에서 고를 수 있으면 **Fierce Pharma** 일간 1개. 그 밖의 판(의료기기·헬스케어 IT 등)과 광고·제휴 메일 수신 동의는 고르지 않습니다.
   - 회사명·직함 같은 필수 칸이 있으면 "Independent / Content creator" 정도로. 결제 화면이 나오면 멈추고 needs_approval.
   - 확인 메일이 오면 확인 링크까지 눌러 주세요.
② 뽑을 것: 가입한 뉴스레터 이름 · 보내는 주소(확인 메일·첫 메일의 From 주소, 도메인만이라도) · 발송 주기 · 확인 링크 클릭 여부
③ 출력: 아래 표 + 확인 시각(KST). 막히면 어디서 왜 막혔는지.

| 뉴스레터 | 보내는 주소(도메인) | 발송 주기 | 확인 링크 | 비고 |
|---|---|---|---|---|

쓰는 곳: `config/newsletters.yaml` 의 `fiercebiotech` (지금 `status: blocked`, match: fiercebiotech.com·questexweb.com) → 결과로 `subscribed`·`match` 갱신, Fierce Pharma 는 한 줄 더함 (docs/36 §9).
