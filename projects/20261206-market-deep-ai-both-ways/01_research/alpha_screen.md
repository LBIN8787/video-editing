# 시장 초과 수익 조건 스크린 (2026-12-07, 💬 이 채널 계산)

> 사용자 지적(12-07): "시장 평균 이상의 수익률을 기본으로 충족해야 한다. 변동성이 적어서 별로 오르지도 내리지도 않는 건 억지 끼워 맞추기다." / "헤지펀드 매니저로서 이익이 안 되거나 얼마 안 되면 아웃."
> → v3 답(규제 전력회사)은 그룹 평균 초과 수익 +7%p 로 **탈락**(서던 −2, XLU −5). AEP·콘에드만 개별 통과권.

- 대상: S&P500 503 + 한국 대형주 53 + ETF. Yahoo 수정종가 2025-01-02 ~ 2026-12-04. ⚠️ 데이터 제공처 값.
- 조건: ① 기준지수(S&P500, 한국은 코스피) 대비 +20%p 이상 ② 2025·2026 각각 초과 ③ AI 꺾임 구간(엔비디아 20거래일 −5% 이하 7개) 평균 + ④ AI 가속 구간(+5% 이상 8개) 평균 +.
- 견고성: 구간 길이 10·20·40일 × 시작점 3가지 = 9가지로 다시 잘라 ③④ 동시 통과 비율.
- 한계: 2년·구간 7~8개 — 운이 섞임. 인과 아님. 업종 묶음으로 봐야 함.

## 개별 통과 50 / 559 (원문)
```
sym       name                    sector            tot   exc  y1ex  y2ex   dnB  hit   upB   w15   mdd
SPY       S&P500                  ETF/IDX            27     0     0     0  -0.8  29%   4.2  -2.6   -19

통과 50 / 559
sym       name                    sector            tot   exc  y1ex  y2ex   dnB  hit   upB   w15   mdd
EL        Estée Lauder Companies  Consumer Stapl     59    32    26     3   8.7  71%   6.1  -2.5   -44
RCL       Royal Caribbean Group   Consumer Discr     48    21     5    13   6.1  71%   7.9  -3.1   -36
STLD      Steel Dynamics          Materials         113    86    36    31   5.9  71%   6.3  -2.5   -27
ULTA      Ulta Beauty             Consumer Discr     57    30    23     4   5.5  71%   6.5  -0.7   -36
NUE       Nucor                   Materials         145   118    27    62   5.4  71%  10.9  -2.4   -27
RL        Ralph Lauren Corporati  Consumer Discr     76    49    37     6   5.1  71%   5.4  -3.1   -36
CASY      Casey's                 Consumer Stapl     85    58    23    24   4.9 100%   5.1  -0.4   -36
GE        GE Aerospace            Industrials       102    75    66     2   6.3  71%   4.7  -2.7   -25
URI       United Rentals          Industrials        68    41     0    34   4.5  71%  11.4  -3.4   -30
NDAQ      Nasdaq, Inc.            Financials         47    20     9     8   4.1  57%   5.0  -1.7   -23
ALLE      Allegion                Industrials        53    26     7    15   4.6  86%   3.8  -1.0   -30
RTX       RTX Corporation         Industrials        84    57    43     7   4.8 100%   3.8  -0.9   -20
EXPD      Expeditors Internation  Industrials        92    65    19    33   3.9  86%   3.5  -1.0   -19
HAS       Hasbro                  Consumer Discr    114    87    33    34   3.5  57%   6.1  -1.8   -27
CBOE      Cboe Global Markets     Financials         92    65    11    42   3.3  71%   4.9   0.6   -37
NEM       Newmont                 Materials         206   179   147     8   3.2  71%   7.5  -1.1   -32
MMM       3M                      Industrials        54    27     8    15   5.7  86%   3.1  -1.3   -19
BNY       BNY Mellon              Financials         96    69    35    21   3.1  71%   5.2  -2.0   -18
KLAC      KLA Corporation         Information Te    132   105    74    13   3.0  43%   9.7  -6.3   -58
VRSN      Verisign                Information Te     68    41     1    33   2.9  71%   5.6  -0.3   -30
CRWD      CrowdStrike             Information Te    208   181    17   120   2.7  43%  11.4  -3.9   -37
NTRS      Northern Trust          Financials         71    44    18    18   2.6  57%   6.6  -2.2   -25
NSC       Norfolk Southern        Industrials        50    23     8    12   2.6  57%   3.9  -1.2   -20
BEN       Franklin Resources      Financials         86    59     8    40   2.6  57%   8.6  -2.2   -24
GD        General Dynamics        Industrials        50    23    14     6   3.7  57%   2.5  -0.4   -18
DLTR      Dollar Tree             Consumer Stapl    100    73    43    17  13.5  86%   2.3  -0.7   -39
PFG       Principal Financial Gr  Financials         52    25     0    21   3.7  86%   2.2  -1.7   -21
AMGN      Amgen                   Health Care        98    71    12    45   4.5  71%   2.2  -0.1   -20
DD        DuPont                  Industrials        76    49    12    28   2.1  71%   5.0  -3.1   -34
APH       Amphenol                Information Te    133   106    79    10   2.0  43%   8.3  -5.0   -28
IVZ       Invesco                 Financials         77    50    37     7   1.9  57%  10.9  -3.9   -37
CSCO      Cisco                   Information Te     94    67    16    37   1.9  43%   7.1  -2.9   -30
PH        Parker Hannifin         Industrials        54    27    23     1   1.8  57%   5.6  -2.9   -27
STT       State Street Corporati  Financials         75    48    17    22   1.7  43%   6.1  -2.4   -26
NDSN      Nordson Corporation     Industrials        68    41     1    33   1.7  71%   5.8  -2.0   -25
FERG      Ferguson Enterprises    Industrials        54    27    12    11   1.5  43%   7.4  -1.5   -20
EBAY      eBay Inc.               Consumer Discr     78    51    24    18   1.5  57%   5.5  -1.0   -21
PM        Philip Morris Internat  Consumer Stapl     67    40    19    14   1.5  71%   2.8   0.1   -21
MNST      Monster Beverage        Consumer Stapl     73    46    29    10   1.8  71%   1.4  -0.1   -18
HWM       Howmet Aerospace        Industrials       107    80    68     4   1.2  57%   8.6  -3.2   -36
LLY       Lilly (Eli)             Health Care        86    59    21    26   4.4  86%   1.1  -1.1   -33
TWLO      Twilio                  Information Te     73    46    12    25   1.0  43%  13.3  -3.9   -45
CVS       CVS Health              Health Care       109    82    69     4   5.3  71%   0.7  -0.0   -27
WELL      Welltower               Real Estate       110    83    33    31   2.3  71%   0.6  -0.1   -13
JNJ       Johnson & Johnson       Health Care        96    69    30    25   2.0  86%   0.5   0.8   -13
ETR       Entergy                 Utilities          54    27     8    14   1.7  71%   0.5  -1.4   -16
INCY      Incyte                  Health Care        73    46    24    14   0.5  57%   2.8  -0.8   -27
CAH       Cardinal Health         Health Care       133   106    58    25   6.4  86%   0.4   0.3   -20
GILD      Gilead Sciences         Health Care        99    72    19    37   2.3  57%   0.2   0.0   -22
JBL       Jabil                   Information Te     72    46    42     0   0.1  43%  12.5  -5.2   -41

```

## 업종 묶음 견고성
```
group       n   exc   w15  robust(dn>0&up>0 share over 9 settings)  dn/up mean
거래소         4    24  -0.4    83%     3.0/  3.2   CBOE:65 NDAQ:20 ICE:-6 CME:18
수탁은행        3    54  -2.2    44%    -1.0/  6.9   BNY:69 STT:48 NTRS:44
방산          6    25  -0.4    76%     2.9/  2.0   RTX:57 GD:23 LMT:10 NOC:3 LHX:8 HII:48
철강          2   102  -2.4    44%     0.6/  7.3   NUE:118 STLD:86
금광          1   179  -1.1    56%     0.5/  8.6   NEM:179
제약          8    42  -0.2    75%     3.4/  1.8   LLY:59 JNJ:69 AMGN:71 GILD:72 MRK:27 ABBV:45 PFE:-3 BMY:-2
규제전력       10     7   0.1    52%     3.1/  0.5   AEP:23 ED:19 DUK:4 SO:-2 XEL:3 D:12 ETR:27 PPL:-9 WEC:9 CMS:-13
전력망장비       4    37  -5.1     8%    -3.9/  8.3   GEV:106 ETN:-21 PWR:81 HUBB:-19
자산운용        7   -13  -3.2    25%    -3.1/  5.4   BLK:-10 BX:-52 KKR:-63 APO:-52 IVZ:50 BEN:59 TROW:-26
증권          5    25  -4.0    18%    -4.7/  8.6   SCHW:-2 IBKR:39 HOOD:48 GS:21 MS:16
필수소비재ETF    1    -3   0.3    67%     2.5/  0.2   XLP:-3
금           1    14  -0.4    44%    -0.4/  2.2   GLD:14
S&P500      1     0  -2.6     0%    -2.6/  4.4   SPY:0

KR top by excess vs KOSPI
SK하이닉스         611   496  -1.8  16.1  -4.9
효성중공업          421   307  -3.4  22.5  -3.9
LS ELECTRIC    349   234  -7.3  15.3  -3.4
삼성E&A          305   190   5.5  14.8  -3.1
삼성전자           262   147  -0.8  12.6  -2.9
미래에셋증권         227   112  -3.6  10.6  -2.7
현대건설           215   100  -0.0  14.6  -2.8
삼성생명           201    86   2.0   9.9  -2.0
두산에너빌리티        172    57  -5.4  18.1  -3.1
삼성물산           153    38  -0.5  11.6  -2.2
하나금융지주         141    26   0.7   5.2  -2.0
한국금융지주         141    26  -0.8   8.3  -3.4
KOSPI 115 -3.1 8.7
```

## 거래소 장기 점검 (2017~2026, 2007~2009)
```
연도별 수익률 % (괄호: S&P500 대비)
year         CBOE         CME        NDAQ         ICE         SPY        NVDA         XLU         AEP
2018     -21( -16)    32( +37)     8( +13)     8( +13)          -5   -31( -26)     4(  +9)     5( +10)
2019      24(  -7)    10( -22)    34(  +3)    24(  -7)          31    77( +46)    26(  -5)    31(  -1)
2020     -21( -40)    -6( -25)    26(  +8)    26(  +8)          18   122(+104)     1( -18)    -9( -27)
2021      42( +14)    29(  +1)    60( +31)    20(  -9)          29   125( +97)    18( -11)    11( -18)
2022      -2( +16)   -23(  -5)   -11(  +7)   -24(  -6)         -18   -50( -32)     1( +20)    10( +29)
2023      44( +18)    31(  +5)    -4( -30)    27(  +1)          26   239(+213)    -7( -33)   -11( -37)
2024      11( -14)    15(  -9)    35( +10)    17(  -7)          25   171(+146)    23(  -2)    18(  -7)
2025      29( +11)    20(  +2)    27(  +9)    10(  -8)          18    39( +21)    16(  -2)    29( +12)
2026      49( +42)    21( +13)    16(  +8)    10(  +2)           8   -25( -33)     6(  -1)    16(  +8)

하락 구간 수익률 %
                      CBOE     CME    NDAQ     ICE     SPY    NVDA    ^VIX     XLU     AEP
2018 Volmageddon     -18.9    -1.4    -7.6   -11.3   -10.1   -10.6   202.0    -6.8    -6.9
2018 4Q 급락           -14.6     1.7   -14.1    -8.7   -19.3   -52.2   205.7    -1.6     4.4
2020 코로나             -36.3   -32.5   -36.5   -29.7   -33.7   -32.4   328.3   -35.4   -32.4
2022 약세장              -6.9   -22.7   -13.8   -31.6   -24.5   -61.8   102.2   -11.3    -5.5
2025 딥시크               2.6     1.0     0.4     2.1    -1.4   -17.0    20.5    -2.3     4.5
2025 관세               -7.3    -2.9   -15.2   -11.0   -12.1   -12.8   143.3    -8.0    -6.0
2026-11 AI 급락          4.6     3.3     2.7     5.7    -3.6   -26.5    22.6     0.7    -1.2

2025~ 일간 수익률과 VIX 변화 상관: {'CBOE': 0.09, 'CME': 0.05, 'NDAQ': -0.49, 'ICE': -0.26, 'SPY': -0.9, 'NVDA': -0.63, 'XLU': -0.34, 'AEP': -0.08}

2008 금융위기 (07-10-09 → 09-03-09): CME −70%, ICE −63%, NDAQ −53%, SPY −55%, XLU −42% (2008년 한 해: CME −69 ICE −57 NDAQ −50 SPY −37)
```

### 읽은 것 (💬)
1. **AI 만의 충격(딥시크 하루, 2026-11 한 달)에는 거래소 4곳이 모두 올랐다**(+0.4~+5.7%). 같은 기간 S&P500 −1.4%, −3.6%.
2. **시장 전체가 무너지는 충격(2018 4분기, 2020 코로나, 2025 관세)에는 같이 빠졌고, 2008 신용위기에는 시장보다 더 빠졌다**(CME −70%). → 거래소는 'AI 꺾임'이 주식 시장 안의 순환·공포로 끝날 때 수혜, **돈줄이 막히는 신용 위기로 번지면 아님.** 사용자의 원래 걱정(채권·자금조달)이 바로 그 갈림길.
3. 해마다 시장을 이기진 않았다 — Cboe 는 2019·2020·2024 에 시장보다 7~40%p 뒤졌다(2024 = AI 가속 해). 2년 성적만으로 '늘 이긴다'고 하면 안 됨.
4. 2025~ 일간 VIX 변화와 상관: Cboe +0.09, CME +0.05 (시장 −0.90) — 공포가 커지는 날에도 시장처럼 빠지지 않음. 나스닥(−0.49)·ICE(−0.26)는 덜함.
