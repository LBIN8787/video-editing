# 대조판 B — 같은 대본·같은 목소리에서 '보여야 이해되는' 8장면만 그래픽(gfx) 대신 글자 카드(motionboard)로
# (2026-12-03 사용자: "그 풀어쓰는 내용도 그래픽 등을 통하여 설명한 장면과 아닌 장면 각각 대조하여 생성해주세요")
# python scripts/pqc_20261203/make_cards.py → projects/20261203-market-pqc-lattice-cards (음성·나머지 장면은 A 에서 복사해 다시 만들지 않음)
import json, pathlib, shutil

ROOT = pathlib.Path(__file__).resolve().parents[2]
A = ROOT / "projects/20261203-market-pqc-lattice"
B = ROOT / "projects/20261203-market-pqc-lattice-cards"


def card(x, y, icon, label, value, w=540):
    return {"kind": "card", "x": x, "y": y, "icon": icon, "label": label, "value": value, "w": w}


def tx(y, s, size=40):
    return {"kind": "text", "x": 960, "y": y, "text": s, "size": size}


X3 = (380, 960, 1540)
CARDS = {
    "gfx_lock": ("공개키 암호 = 인터넷의 자물쇠",
                 {"l": card(X3[1], 330, "lock", "공개키 암호", "이름은 어렵지만 원리는 자물쇠", 480),
                  "a": card(X3[0], 330, "key", "공개 열쇠", "모두에게 공개 — 누구나 잠금"), "b": card(X3[2], 330, "key", "개인 열쇠", "받는 사람 한 명만 — 그 사람만 엶"),
                  "e1": tx(640, "한쪽으로 계산하기: 쉬움"), "e2": tx(740, "거꾸로 풀기: 엄청나게 어려운 수학 문제")},
                 [["l"], ["a", "b"], ["e1", "e2"]]),
    "gfx_rsa": ("옛 자물쇠 두 종류와 양자컴퓨터",
                {"a": card(X3[0], 330, "key", "RSA", "곱하긴 쉽고 쪼개긴 어려움 (600자리 넘는 수)", 560), "b": card(X3[2], 330, "key", "타원곡선 암호", "곡선 위 계산을 되짚기 어려움", 560),
                 "c": card(960, 640, "atom", "양자컴퓨터 + 쇼어 알고리즘(1994)", "충분히 커지면 둘 다 풂", 760),
                 "a1": {"kind": "arrow", "from": "a", "to": "c"}, "a2": {"kind": "arrow", "from": "b", "to": "c"}},
                [["a"], ["b"], ["a1", "a2", "c"]]),
    "gfx_harvest": ("지금 모으고 나중에 푼다 · 새 자물쇠",
                    {"a": card(X3[0] + 100, 330, "database", "수확 후 해독", "지금 몰래 모으고, 나중에 푼다", 640),
                     "b": card(X3[2] - 100, 330, "lock", "양자 내성 암호", "양자컴퓨터를 견디는 새 자물쇠 · 대표 ML-KEM(2024)", 700),
                     "e1": tx(680, "새 자물쇠가 기대는 문제: 격자 문제")},
                    [["a"], ["b", "e1"]]),
    "gfx_lattice3d": ("격자 문제",
                      {"a": card(X3[0], 330, "layers", "격자", "점이 바둑판처럼 깔린 공간"), "b": card(X3[1], 330, "layers", "격자 문제", "흔든 점의 원래 자리 찾기"),
                       "c": card(X3[2], 330, "layers", "768차원", "양자컴퓨터로도 너무 어렵다고 봄"),
                       "e1": tx(680, "2·3차원: 눈으로도 찾음 → 수백 차원: 매우 어려움")},
                      [["a"], ["b"], ["c", "e1"]]),
    "gfx_blocks": ("영향 없음의 이유 ① — 짓는 방식",
                   {"a": card(X3[0] + 100, 330, "layers", "새 표준 자물쇠", "256칸 블록 · 단단하게 = 블록을 더 붙임", 680),
                    "b": card(X3[2] - 100, 330, "cpu", "새 풀이법", "블록이 클수록 유리", 600),
                    "e1": tx(660, "블록 크기가 256에 묶임 → 지금 크기에선 오히려 더 비쌈"), "e2": tx(760, "빠른 건 아무도 안 쓰는 거대한 크기에서뿐", 36)},
                   [["a"], ["b", "e1", "e2"]]),
    "gfx_scale": ("영향 없음의 이유 ② — 규모",
                  {"a": card(X3[0] + 100, 330, "cpu", "한 단계에 필요한 준비물", "2의 840제곱 개", 640),
                   "b": card(X3[2] - 100, 330, "globe", "관측 가능한 우주의 원자", "2의 266제곱 개", 640),
                   "e1": tx(680, "우주의 원자를 다 써도 한 단계를 못 밟음")},
                  [["a"], ["b", "e1"]]),
    "gfx_mosca": ("모스카의 계산 — 왜 '즉시'인가",
                  {"a": card(X3[0], 330, "timer", "비밀을 지킬 기간", "의료 기록·기밀 = 수십 년"), "b": card(X3[1], 330, "clock", "+ 바꾸는 데 걸리는 시간", "새 자물쇠로 다 바꾸기까지"),
                   "c": card(X3[2], 330, "hourglass", "> 양자컴퓨터까지 남은 시간", "→ 이미 늦음"),
                   "e1": tx(680, "AI: 남은 시간을 아무도 장담 못 하게 만듦")},
                  [["a", "b"], ["c"], ["e1"]]),
    "gfx_hybrid": ("답: 자물쇠 두 개 (하이브리드)",
                   {"a": card(X3[0] + 100, 330, "lock", "옛 방식", "양자컴퓨터에 뚫려도 → 새 방식이 버팀", 660),
                    "b": card(X3[2] - 100, 330, "lock", "새 방식", "약점이 있어도 → 옛 방식이 막음", 660),
                    "e1": tx(620, "하이브리드 = 둘 다 뚫려야 열림"),
                    "c": card(960, 820, "shield-check", "이미 기본값", "크롬 같은 주요 브라우저 · OpenSSH", 760)},
                   [["a", "b", "e1"], ["c"]]),
}

if B.exists():
    for sub in ("02_script", "01_research"):
        shutil.rmtree(B / sub, ignore_errors=True)
B.mkdir(exist_ok=True)
for sub in ("01_research", "02_script", "03_voice"):
    if (A / sub).exists():
        shutil.copytree(A / sub, B / sub, dirs_exist_ok=True)
(B / "04_assets").mkdir(exist_ok=True)
shutil.copytree(A / "04_assets/footage", B / "04_assets/footage", dirs_exist_ok=True)
shutil.copy(A / "edit.yaml", B / "edit.yaml")
H = json.loads((A / "02_script/hybrid.json").read_text(encoding="utf-8"))
changed = []
for i, s in enumerate(H["scenes"]):
    k = (s.get("clip") or {}).get("src", "")
    if s["type"] == "footage" and k in CARDS:
        title, els, do = CARDS[k]
        beats = [dict(b, do=d) for b, d in zip(s["beats"], do)]
        H["scenes"][i] = {"type": "motionboard", "id": s["id"], "chapter": s["chapter"], "label": s["label"].replace("개념 재현 · ", "") + " · (대조판 B: 글자 카드)",
                          "title": title, "els": els, "beats": beats,
                          "decide": dict(s["decide"], pick="motionboard", why="대조판 B — 같은 내용을 그래픽 대신 글자 카드로 (A 와 비교용)")}
        changed.append(s["id"])
        H["footage"].pop(k, None)
H["direction"]["pick"] = "대조판 B — 설명 8장면을 글자 카드로 (나머지는 A 와 같음)"
(B / "02_script/hybrid.json").write_text(json.dumps(H, ensure_ascii=False, indent=1), encoding="utf-8")
# A 에서 그린 장면 영상(같은 장면)은 그대로 복사해 다시 그리지 않음
for s in H["scenes"]:
    if s["id"] in changed:
        continue
    for ext in ("mp4", "sig"):
        f = A / "04_assets" / f"hb_{s['id']:03d}.{ext}"
        if f.exists():
            shutil.copy(f, B / "04_assets" / f.name)
print("카드로 바꾼 장면", changed)
