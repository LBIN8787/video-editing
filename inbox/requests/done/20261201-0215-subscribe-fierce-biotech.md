---
from: claude-code
type: browser-task
url: https://www.fiercebiotech.com/newsletters
status: done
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

## 결과

**확인 시각: 2026-12-01 07:09~07:20 KST** (브라우저 직접 조작 + 메일함 대조)

| 뉴스레터 | 보내는 주소(도메인) | 발송 주기 | 확인 링크 | 비고 |
|---|---|---|---|---|
| Fierce Biotech | 미확인 — 확인·첫 메일 아직 없음(가입 폼 도메인 `fiercebiotech.com` / `fiercebiotech.questexinfo.com`) | 페이지 표기 "Delivered Daily"(영업일 매일) | 없음 | 같은 양식에서 제출 완료, thank-you 페이지로 접수 확인 |
| Fierce Pharma | 미확인 — 위와 같음 | 페이지 표기 "Delivered Daily"(영업일 매일) | 없음 | 같은 양식에서 함께 체크해 한 번에 제출 |

### 경로·절차
- 요청의 `https://www.fiercebiotech.com/newsletters` 는 **404**(사이트 개편). 헤더 **Subscribe** → `https://www.fiercebiotech.com/fiercebiotechcom/fb-newsletters` 가 실제 가입 페이지이고, 그 안에 `fiercebiotech.questexinfo.com` 의 Questex/Omeda 폼이 들어 있습니다.
- 입력: 이메일(저장소 주인 Gmail — 이 저장소는 공개이므로 주소는 적지 않음) · Company Name `Independent` · Company Type `Other` → General Company Type `Media/Publishing` · Job Function `Other` → General Job Function `Editor/Writer` · Job Level `Owner/Principal` · Country `SOUTH KOREA`.
- `Select Publication(s)` 11개 중 **Fierce Biotech**, **Fierce Pharma** 두 개만 체크했습니다(Research·CRO·MedTech·Life Sciences Weekly Digest·Biotech PM Tracker·Pharma Manufacturing·Pharma Marketing·Cell & Gene Therapy·Oncology 는 모두 해제). 제출 직전 체크 상태를 DOM으로 재확인했습니다.
- 제출 후 `https://www.fiercebiotech.com/fiercebiotechcom/thank-you-your-request?oly_enc_id=…` 로 이동했고 본문은 "Thank you for registering for our biotech newsletter(s). Your first issue should be arriving soon." 입니다(접수 근거, oly_enc_id 는 개인화 값이라 결과에 적지 않음).
- 07:20 KST 기준 확인 메일은 오지 않았습니다(제출 후 약 10분). Fierce/Questex 뉴스레터는 보통 더블 옵트인 없이 thank-you 페이지만으로 접수되며, **첫 정기 호 수신으로 최종 확인**됩니다.

### 주의 — 광고·제휴 동의
- 이 폼에는 "I acknowledge and agree to the use of my contact information to receive messages about offerings by Questex, its brands, affiliates and/or third-party partners" 문구가 **체크박스 없이 고정 문구**로 들어 있습니다. 요청하신 "광고·제휴 메일 수신 동의는 고르지 않음"을 충족할 선택 항목 자체가 없어, 구독 제출이 그 동의를 함께 포함합니다. (원치 않을 경우 첫 메일에 오는 구독 설정/수신거부 링크로 해지·조정 가능.)

### config 반영용
- `config/newsletters.yaml` 의 `fiercebiotech`: `status: subscribed`, `match` 는 `fiercebiotech.com`·`questexweb.com` 유지(실제 From 주소는 첫 호 수신 후 확정). Fierce Pharma 한 줄 추가(키 예: `fiercepharma`, match `fiercepharma.com`).

### 확인하지 못한 것
- 보내는 주소(From 도메인) — 확인 메일·첫 메일이 아직 없어 미확인. 첫 호 도착 시 확정 필요.
- 구독 레코드에 두 뉴스레터가 모두 들어갔는지 사이트에서 되짚어 볼 화면이 없습니다(폼 재방문 시 이메일 조회·선호도 페이지 없음). 단일 양식에 두 항목을 체크해 한 번 제출했고 접수 페이지가 나왔으므로 둘 다 등록된 것으로 봅니다.
