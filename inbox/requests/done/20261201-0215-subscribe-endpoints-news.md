---
from: claude-code
type: browser-task
url: https://endpts.com/newsletters/
status: done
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

## 결과

**확인 시각: 2026-12-01 07:05~07:14 KST** (브라우저 직접 조작 + 메일함 대조)

| 뉴스레터 | 보내는 주소(도메인) | 발송 주기 | 확인 링크 | 비고 |
|---|---|---|---|---|
| Endpoints News — Main Edition | `drew@endpointsnews.com` (표시 이름 "Drew Armstrong and the Endpoints News Team", Campaign Monitor `cmail19.com` 경유) | 영업일 11:30 AM ET (사이트 표기 "Business days at 11:30 AM ET") | 없음 — 더블 옵트인 확인 링크 없음 | 무료 registered 계정으로 구독 완료. 환영 메일 2026-12-01 07:06:39 KST 수신 |
| Endpoints Weekly | 위와 같은 발신 체계(`endpointsnews.com`) | 토요일 6 AM ET | 없음 | 07:13 KST 계정 설정 화면에서 구독 스위치 ON 확인 |

### 경로·절차
- 요청에 적힌 `https://endpts.com/newsletters/` 는 `https://endpoints.news/newsletters/` 로 넘어가 **404** 였습니다. 실제 가입 페이지는 사이트의 무료 뉴스레터 랜딩 **`https://endpoints.news/main-edition-sign-up`** 입니다.
- 폼 입력: 이메일(저장소 주인 Gmail — 이 저장소는 공개이므로 주소는 적지 않음) · 이름 `Byeongin Lim` · 회사 `Independent` · 직함 `Content creator`. 유료(Insider/Enterprise) 화면은 열지 않았고 결제는 없습니다.
- 계정은 이메일 1회용 코드 로그인 방식입니다. 코드 메일 발신 주소 `help@endpointsnews.com`, 07:07:56 KST 수신. 코드 입력 후 뜬 passkey 등록 유도는 "not now" 로 건너뛰었습니다(비밀번호·패스키 새로 만들지 않음).
- 확인(더블 옵트인) 링크가 없어서, 로그인 후 `https://account.endpoints.news/newsletters` 에서 구독 상태를 직접 확인했습니다(07:13 KST 페이지 새로고침으로 재확인).
  - **ON**: Main Edition, Endpoints Weekly
  - **OFF**: Endpoints Pharma, Endpoints FDA+, Endpoints Manufacturing, Breaking News Alerts(Biopharma·Healthcare), Post-Hoc, Early Edition, Endpoints Health Tech, Endpoints Events, Endpoints Webinars Digest, **Partner Communications(광고·제휴)**, Endpoints Updates, Endpoints Signal Intelligence

### 받은 확인 메일
- 2026-12-01 07:06:39 KST · 제목 `Welcome to Endpoints, Byeongin Lim` · From `Drew Armstrong and the Endpoints News Team <drew@endpointsnews.com>`
- 본문에 "you have been subscribed to **Main Edition** / Biopharma / The top biopharma news and analysis of the day / Business days at 11:30 AM ET" 명시(구독 확정 근거).
- 같은 메일에 "스팸·프로모션함에 들어가면 Primary로 옮기거나 Report not spam 사용" 안내가 있습니다.

### config 반영용
- `config/newsletters.yaml` 의 `endpoints`: `status: subscribed`, `match` 에 **`endpointsnews.com`**(환영 메일 From 도메인) 추가 권장. 사이트 도메인 `endpt.com`·`endpoints.news` 는 그대로 두면 됩니다.

### 확인하지 못한 것
- 정기 첫 호 수신은 아직 없습니다(가입 07:06 KST, 발송은 영업일 11:30 AM ET). 첫 호 도착으로 최종 확인됩니다.
- 유료 기사 열람 한도(무료 registered 사용자 월 몇 편)는 이번 요청 범위가 아니라 확인하지 않았습니다.
