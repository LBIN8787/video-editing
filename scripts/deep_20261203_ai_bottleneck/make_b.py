"""B 판(그래픽판) — A 판 hybrid.json 에서 '이해시키는' 설명 장면 여섯 개를 2D·3D 그래픽 클립(footage gfx_*)으로 바꾼다.
대본·음성·나머지 장면은 A 와 같음 → 장면별 비교 (2026-12-04 사용자: "설명이 필요한 부분은 2D그래픽과 3D그래픽을 활용해서 따로 한번 생성해보세요 비교하게요").
python scripts/deep_20261203_ai_bottleneck/make_b.py   → projects/20261203-market-deep-ai-bottleneck-gfx/02_script/hybrid.json
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
A = ROOT / "projects/20261203-market-deep-ai-bottleneck"
B = ROOT / "projects/20261203-market-deep-ai-bottleneck-gfx"
REFS = ["manual/templates/market-analysis.md#2-2", "manual/13-script.md#5-1"]

# 장면 번호(1부터) → (gfx 키, 라벨, 의도, 왜)
SWAP = {
    4: ("factory", "개념 재현 · 단순화 — AI 데이터센터를 공장으로", "네 칸이 무엇을 하는지 공장의 움직임으로 안다",
        "용어 넷(GPU·ASIC·HBM·광통신)을 카드로 정의하면 이름만 남음 — 기계·작업대·컨베이어·전기가 말하는 순간 생기고 돌아감"),
    10: ("optic", "개념 재현 · 단순화 — 코히런트 2026.11 콜 · 루멘텀 2026 발표", "빨리 늘지만 아직 모자라고, 대신할 길이 있다는 것을 안다",
         "'1년에 두 배'와 '2027 주문 다 참'을 막대·달력으로, 구리/빛을 장 두 개의 등각 3D 로"),
    13: ("memory", "개념 재현 · 단순화 — SK하이닉스 3분기 실적 · 마이크론 원고 · 트렌드포스 2026.11", "메모리 시계가 왜 2~4년인지 안다",
         "장기계약 = 주인 정해진 상자, 새 공장 = 짓기 막대 + 처음엔 낮은 생산 곡선 — 카드 문장으로는 '왜 오래'가 안 보임"),
    16: ("queue", "개념 재현 · 단순화 — GE 버노바 보도자료 · 6년은 가장 길게 잡은 가설", "줄 길이를 몇 년 단위로 느낀다",
         "122GW·5GW 숫자를 원전 수·줄·분기 계수기로 — 나눗셈을 눈으로"),
    17: ("why", "개념 재현 · 단순화 — 변압기 대기는 보도된 조사(우드매켄지)", "전력이 돈으로 빨리 안 풀리는 이유 셋을 안다",
         "세 이유를 각각 한 동작(바꿔 끼우기 ✗·허가 도장·변압기 대기 막대)으로"),
    23: ("detour", "개념 재현 · 단순화 — 파텔(드와르케시 2026.3) · 야누스 헨더슨 추산", "자가 발전이 '줄 건너뛰기'라는 것을 안다",
         "전력망 줄에서 한 곳이 옆길로 빠져 옆에서 직접 전기를 만드는 장면 — 용어보다 동작"),
}


def main():
    spec = json.loads((A / "02_script/hybrid.json").read_text(encoding="utf-8"))
    foot = spec.setdefault("footage", {})
    for n, (key, label, intent, why) in SWAP.items():
        sc = spec["scenes"][n - 1]
        old = sc["type"]
        src = f"gfx_{key}"
        foot[src] = {"file": f"{src}.mp4", "url": "", "who": "이 채널", "credit": "이 채널 자체 그래픽 (개념 재현)", "license": "자체 제작",
                     "rights": "own", "cover": False, "title": src, "date": "2026-12-04"}
        new = {"type": "footage", "clip": {"src": src, "start": 0, "frame": "full"}, "label": label,
               "beats": [{"say": b["say"]} for b in sc["beats"]], "id": sc["id"], "chapter": sc.get("chapter")}
        if sc.get("title"): new["title"] = sc["title"]
        new["decide"] = {"situation": (sc.get("decide") or {}).get("situation", "structure"), "pick": "footage",
                         "over": [{"id": old, "why_not": "B 판 비교 — A 판은 카드로 정의, 여기는 이해를 그래픽이 맡고 작은 뜻 카드가 정리 (§2-2)"}],
                         "why": why, "intent": intent, "refs": REFS,
                         "differs": "B 판(그래픽) — 같은 대본·음성의 A 판(카드)과 장면별 비교용"}
        spec["scenes"][n - 1] = new
    (B / "02_script").mkdir(parents=True, exist_ok=True)
    (B / "02_script/hybrid.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    print("B 판:", ", ".join(f"#{n}→gfx_{k[0]}" for n, k in SWAP.items()))


if __name__ == "__main__":
    main()
