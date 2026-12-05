# 그래픽 + 카드 판 (v3) — 매뉴얼 v183 '용어는 포장, 뜻이 본질'으로 설명 8장면 대본을 다시 쓰고(뜻 먼저 → 이름은 뒤),
# 그래픽(gfx3.py, 말하는 단어에 맞춰 움직임 + 왼쪽 위 뜻 카드)과, 원리 그래픽이 넷 이어진 뒤 '지도' 카드 한 장을 더한다.
# (2026-12-04 사용자: "그래픽과 카드를 같이쓰는게 더 좋네요" · "전문용어는 껍데기 포장이에요 본질은 그 안에 있는 사람들이 쉽게 이해 할 수 있는 설명이구요")
# PYTHONPATH=. python scripts/pqc_20261203/make_mix.py → projects/20261203-market-pqc-lattice-mix
import json, pathlib, shutil, copy

ROOT = pathlib.Path(__file__).resolve().parents[2]
A = ROOT / "projects/20261203-market-pqc-lattice"
M = ROOT / "projects/20261203-market-pqc-lattice-mix"

SAY = {
    "gfx_lock": [
        "은행 앱에 로그인하거나 메시지를 보낼 때, 내 정보는 그대로 날아가지 않습니다. 자물쇠를 채운 상자에 담겨 오가죠. 중간에 누가 가로채도 열 수 없게요.",
        "이 자물쇠는 특이합니다. 잠그는 열쇠는 누구에게나 나눠 줘서 아무나 잠글 수 있고, 여는 열쇠는 받는 사람 한 명만 갖고 있습니다. 열쇠 하나를 공개해 두는 방식이라, 공개키 암호라고 부릅니다.",
        "그럼 나눠 준 열쇠를 보고 여는 열쇠를 거꾸로 만들어 내면 되지 않을까요. 그게 안 되는 게 핵심입니다. 두 열쇠는 한쪽으로 계산하긴 쉬운데, 되짚기는 엄청나게 어려운 수학 문제로 엮여 있거든요.",
    ],
    "gfx_rsa": [
        "가장 많이 쓰는 방식은 곱셈을 씁니다. 61 곱하기 53은 금방 3,233이 나오죠. 그런데 3,233만 주고 어떤 두 수를 곱한 거냐고 물으면, 작은 수부터 하나씩 나눠 봐야 합니다. 실제로는 600자리가 넘는 수를 써서, 지금의 컴퓨터로는 영리한 방법을 써도 사실상 끝나지 않습니다. 이 방식을 RSA라고 부릅니다.",
        "또 하나는 곡선 위의 점을 씁니다. 정해진 규칙대로 점을 여러 번 옮기기는 쉬운데, 옮긴 끝 점만 보고 몇 번 옮겼는지 되짚기는 어렵습니다. 이건 타원곡선 암호라고 부르죠.",
        "그런데 이 두 가지 어려움을 한꺼번에 무너뜨릴 기계가 있습니다. 양자컴퓨터입니다. 지금의 컴퓨터와 계산하는 원리가 달라서, 충분히 커지면 두 문제를 금방 푸는 방법이 이미 1994년에 나와 있습니다. 찾은 수학자의 이름을 따서 쇼어 알고리즘이라고 부릅니다.",
    ],
    "gfx_harvest": [
        "그런 양자컴퓨터는 아직 없습니다. 그래도 걱정하는 이유가 있습니다. 지금 오가는 잠긴 정보를 누군가 통째로 모아 두면, 그 컴퓨터가 생기는 날 한꺼번에 열 수 있으니까요. 지금 거둬 두고 나중에 푼다고 해서, 수확 후 해독이라고 부릅니다.",
        "그래서 미국 표준기관은 2024년, 양자컴퓨터로도 풀기 어렵다고 보는 새 자물쇠를 표준으로 정했습니다. 대표가 ML-KEM입니다. 이 새 자물쇠는 곱셈이 아니라 전혀 다른 문제에 기댑니다. 점들이 바둑판처럼 늘어선 모양, 격자입니다.",
    ],
    "gfx_lattice3d": [
        "바둑판처럼 점이 규칙적으로 깔린 모양을 떠올려 보세요. 입체로 쌓으면 이렇게 정육면체 모양이 됩니다. 이런 점들의 배열을 격자라고 부릅니다.",
        "이제 문제를 냅니다. 어떤 점 근처에서 살짝 벗어난 위치를 하나 찍어 주고, 원래 어느 점이었는지 맞히라는 겁니다. 방향이 둘이나 셋뿐이면 눈으로 봐도 바로 찾습니다.",
        "그런데 방향이 수백 개면 이야기가 달라집니다. 널리 쓰는 새 자물쇠는 방향이 768개인 격자를 씁니다. 둘러봐야 할 이웃 점이 너무 많아서, 양자컴퓨터로도 답을 찾기 어렵다고 여겨집니다. 새 자물쇠의 단단함은 여기서 나옵니다.",
    ],
    "gfx_blocks": [
        "그럼 앤트로픽이 찾은 공격은 왜 이 자물쇠를 못 열까요. 첫째는 짓는 방식입니다. 새 자물쇠는 256칸짜리 블록을 이어 붙여 짓습니다. 더 단단하게 만들 때도 블록을 키우지 않고, 같은 블록을 더 붙이죠.",
        "그런데 새 공격은 블록 하나가 아주 클 때만 빨라집니다. 블록이 256칸으로 정해져 있으니, 지금 쓰는 크기에서는 오히려 기존 공격보다 더 오래 걸립니다. 빠른 건 아무도 쓰지 않는 거대한 블록에서뿐입니다.",
    ],
    "gfx_scale": [
        "둘째는 규모입니다. 이 공격은 계산을 한 걸음 내디딜 때마다, 양자컴퓨터 안에 같은 재료를 엄청나게 많이 복사해 둬야 합니다. 논문의 예시에서 그 수가 2를 840번 곱한 만큼입니다.",
        "감이 잘 안 오죠. 우리가 볼 수 있는 우주 전체의 원자를 다 세어도, 2를 266번 곱한 정도입니다. 우주의 원자를 하나도 빠짐없이 재료로 써도, 첫걸음조차 못 뗀다는 뜻입니다.",
    ],
    "gfx_mosca": [
        "그럼 왜 옛 자물쇠는 지금 급할까요. 계산은 간단합니다. 먼저 이 정보가 몇 년 동안 비밀이어야 하는지 봅니다. 의료 기록이나 나라의 기밀이면 수십 년이죠. 여기에 새 자물쇠로 전부 바꾸는 데 걸리는 시간을 더합니다.",
        "이 합이 양자컴퓨터가 나올 때까지 남은 시간보다 길면, 이미 늦은 겁니다. 지금 누가 모아 간 정보가, 아직 비밀이어야 할 때 열려 버리니까요. 캐나다의 암호학자 미셸 모스카가 정리한 계산입니다.",
        "그리고 AI는, 그 남은 시간이 얼마나 짧을지 누구도 장담하지 못하게 만들었습니다.",
    ],
    "gfx_hybrid": [
        "그래서 지금의 답은 문에 자물쇠를 두 개 거는 겁니다. 옛 자물쇠와 새 자물쇠를 함께 걸어서, 둘 다 뚫려야 문이 열리게 하죠. 새 자물쇠에 혹시 모를 약점이 있어도 옛 자물쇠가 막고, 옛 자물쇠가 양자컴퓨터에 뚫려도 새 자물쇠가 버팁니다. 둘을 섞었다고 해서 하이브리드라고 부릅니다.",
        "이 방식은 이미 크롬 같은 주요 브라우저와, 개발자들이 서버에 접속할 때 쓰는 프로그램에서 기본으로 켜져 있습니다.",
    ],
}


def card(x, y, icon, label, value, w=520):
    return {"kind": "card", "x": x, "y": y, "icon": icon, "label": label, "value": value, "w": w}


# 원리 그래픽 넷(자물쇠 → 곱셈·곡선 → 미리 모으기 → 격자)이 이어진 뒤, 지도처럼 한 장으로 묶는 카드 (템플릿 §2-2 '쓰지 않는 것' 셋째)
MAP = {"type": "motionboard", "id": 21, "chapter": 1, "label": "지금까지 본 것 — 정리 카드",
       "title": "지금까지: 옛 자물쇠 → 새 자물쇠",
       "els": {"a": card(330, 360, "lock", "옛 자물쇠", "곱셈·곡선 — 거꾸로 풀기 어려움", 500),
               "b": card(960, 360, "atom", "양자컴퓨터", "커지면 옛 자물쇠를 금방 엶", 500),
               "c": card(1590, 360, "layers", "새 자물쇠", "점들의 바둑판(격자) — 양자컴퓨터도 어려움", 560),
               "a1": {"kind": "arrow", "from": "a", "to": "b"}, "a2": {"kind": "arrow", "from": "b", "to": "c"},
               "e1": {"kind": "text", "x": 960, "y": 680, "text": "그 사이: 지금 모아 두고 나중에 여는 위험", "size": 40}},
       "beats": [{"say": "정리하면, 지금 쓰는 자물쇠는 곱셈과 곡선의 어려움에 기대고, 양자컴퓨터가 커지면 열립니다.", "do": ["a", "a1", "b"], "at": {"a": "지금", "a1": "양자컴퓨터가", "b": "양자컴퓨터가"}},
                 {"say": "그래서 미리 모아 두는 위험을 막으려고, 격자에 기대는 새 자물쇠로 옮겨 가는 중입니다.", "do": ["e1", "a2", "c"], "at": {"e1": "미리", "a2": "격자에", "c": "새"}}],
       "decide": {"situation": "point", "pick": "motionboard",
                  "over": [{"id": "footage", "why_not": "원리는 앞의 그래픽 넷이 보여 줌 — 여기는 그것들을 한눈에 묶는 자리"}],
                  "why": "지도처럼 볼 정보 = 카드 (2026-12-04 사용자, 시장 템플릿 §2-2): 원리 그래픽이 넷 이어진 뒤 무엇이 무엇으로 이어지는지 한 장으로",
                  "intent": "옛 자물쇠 → 양자컴퓨터 → 새 자물쇠의 흐름을 한 장으로 다시 본다", "refs": ["manual/templates/market-analysis.md#2-2"]}}

if M.exists():
    for sub in ("02_script", "01_research"):
        shutil.rmtree(M / sub, ignore_errors=True)
M.mkdir(exist_ok=True)
for sub in ("01_research", "02_script", "03_voice"):
    shutil.copytree(A / sub, M / sub, dirs_exist_ok=True)
(M / "04_assets/footage").mkdir(parents=True, exist_ok=True)
for f in (A / "04_assets/footage").iterdir():
    if f.name.startswith("gfx_"):
        continue
    (shutil.copytree if f.is_dir() else shutil.copy)(f, M / "04_assets/footage" / f.name, **({"dirs_exist_ok": True} if f.is_dir() else {}))
shutil.copy(A / "edit.yaml", M / "edit.yaml")
(M / "02_script/gfx_timing.json").unlink(missing_ok=True)

H = json.loads((A / "02_script/hybrid.json").read_text(encoding="utf-8"))
out, changed = [], []
for s in H["scenes"]:
    k = (s.get("clip") or {}).get("src", "")
    if s["type"] == "footage" and k in SAY:
        s = copy.deepcopy(s); k3 = k.replace("gfx_", "gfx3_")
        assert len(SAY[k]) == len(s["beats"]), k
        s["beats"] = [dict(b, say=t) for b, t in zip(s["beats"], SAY[k])]
        s["clip"]["src"] = k3
        s["decide"] = dict(s["decide"], why=s["decide"]["why"] + " · v3: 뜻 먼저 대본(13 §5-1) + 말하는 단어에 맞춘 그래픽 + 왼쪽 위 뜻 카드(템플릿 §2-2)")
        meta = dict(H["footage"].pop(k)); meta.update(file=f"{k3}.mp4", title=k3, date="2026-12-04")
        H["footage"][k3] = meta; changed.append(s["id"])
    out.append(s)
    if s.get("clip", {}).get("src") == "gfx3_lattice3d":
        out.append(MAP); changed.append(MAP["id"])
H["scenes"] = out
H["direction"]["pick"] = "그래픽 + 카드 판(v3) — 이해시키는 장면은 그래픽 + 뜻 카드, 지도처럼 볼 정보는 카드 (시장 템플릿 §2-2)"
(M / "02_script/hybrid.json").write_text(json.dumps(H, ensure_ascii=False, indent=1), encoding="utf-8")
for s in H["scenes"]:   # 안 바뀐 장면의 렌더는 A 에서 그대로
    if s["id"] in changed:
        continue
    for ext in ("mp4", "sig"):
        f = A / "04_assets" / f"hb_{s['id']:03d}.{ext}"
        if f.exists():
            shutil.copy(f, M / "04_assets" / f.name)
print("바뀐 장면", changed, "· 전체", len(H["scenes"]))
