"""C 판 — 섞은 최종판(3D 6장면)에서 '그래픽이 필요한 박자만 그래픽, 나머지는 카드'로 나눈다.

2026-12-05 사용자 (섞은 최종판을 보고): "그래픽에 보완 할 요소가 있다면 보완해주세요 일단 전 칩관련 그래픽은 딱 깔끔하고 좋았어요"
                                       "현재 영상은 너무 그래픽에만 치우친거같은데 그래픽을 사용해야 하는 장면에서만 그래픽을 아닌 구간은 카드형태를 써주세요"
기준(템플릿 §6): 이해(어떻게 작동하나·왜) = 그래픽 / 한눈에 보기(이름·숫자·일정·전망·목록) = 카드.
3D 클립은 다시 만들지 않는다 — 카드로 뺀 박자 뒤의 그래픽 장면은 같은 클립을 그 박자가 시작하던 시각부터 튼다(clip.start).
카드는 같은 편 A 판(카드판)의 카드를 그대로 쓴다(같은 대사용으로 이미 만든 디자인).

python scripts/deep_20261203_ai_bottleneck/make_c.py   (기준본은 02_script/hybrid_mix_v1.json 에 한 번 보관)
"""
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parents[2]
A = ROOT / "projects/20261203-market-deep-ai-bottleneck"
B = ROOT / "projects/20261203-market-deep-ai-bottleneck-gfx"
REFS = ["manual/templates/market-analysis.md#6"]
WHY_USER = "2026-12-05 사용자: '그래픽을 사용해야 하는 장면에서만 그래픽을 아닌 구간은 카드형태를 써주세요'"

# 옛 장면 번호 → 박자마다 'g'(그래픽) 또는 카드(A 판 els 이름 목록). 이어지는 그래픽 박자는 한 장면으로 묶는다.
PLAN = {
    4: ["g", ["rule"]],                    # 공장 짓기(칩·HBM·빛·전기의 자리) = 그래픽 · 잣대(몇 년?) = 카드
    10: [["fast"], "g"],                   # 코히런트 두 배·2027 다 참 = 카드 · 짧은 거리는 구리로 대신 = 그래픽
    13: [["lta"], "g", ["tf"]],            # 장기계약 = 카드 · 세 곳뿐·새 공장 늦게 늘어남 = 그래픽 · 트렌드포스 전망 = 카드
    17: [["r1", "r2", "r3"]],              # 이유 셋 = 한눈에 보는 목록 → 카드
    23: [["p1", "p2"], "g"],               # 파텔의 결론 요약 = 카드 · 자가 발전으로 돌아가는 길 = 그래픽
}
# 카드만 따로 선 장면에서의 자리 (A 판에서는 다른 카드와 한 판이라 자리가 치우쳐 있음)
PLACE = {"rule": {"x": 960, "y": 470}, "fast": {"x": 960, "y": 450, "w": 1200}, "lta": {"x": 960, "y": 450},
         "tf": {"x": 960, "y": 450}, "p1": {"x": 520, "y": 470, "w": 760}, "p2": {"x": 1400, "y": 470, "w": 760}}
TITLE = {"rule": "잣대 하나 — 다시 넉넉해지기까지 몇 년?", "fast": "광통신 — 빨리 늘지만 아직 모자라다",
         "lta": "메모리 — 2년 뒤 물건까지 주인이 정해졌다", "tf": "끝을 말하는 쪽 — 트렌드포스",
         "p1": "딜런 파텔의 정리"}


def main():
    mix = B / "02_script/hybrid_mix_v1.json"
    if not mix.exists():
        shutil.copy2(B / "02_script/hybrid.json", mix)
    spec = json.loads(mix.read_text(encoding="utf-8"))
    n_old = len(spec["scenes"])
    a_spec = json.loads((A / "02_script/hybrid.json").read_text(encoding="utf-8"))
    tl = {t["scene"]: t for t in json.loads((B / "05_edit/hybrid_timeline.json").read_text(encoding="utf-8"))}
    out, moved = [], {}   # moved: 새 번호 → 옛 번호 (그대로 옮긴 장면 — 렌더 캐시를 옮겨 씀)
    for sc in spec["scenes"]:
        old = sc["id"]
        if old not in PLAN:
            out.append(dict(sc))
            moved[len(out)] = old
            continue
        a_sc = a_spec["scenes"][old - 1]
        assert [b["say"] for b in a_sc["beats"]] == [b["say"] for b in sc["beats"]], f"#{old} A 판과 대사가 다름"
        groups = []
        for k, kind in enumerate(PLAN[old]):
            if kind == "g" and groups and groups[-1][0] == "g":
                groups[-1][1].append(k)
            else:
                groups.append(("g" if kind == "g" else "c", [k], kind))
        for key, ks, kind in groups:
            beats = [dict(sc["beats"][k]) for k in ks]
            if key == "g":
                s2 = json.loads(json.dumps(sc))
                s2["beats"] = beats
                t0 = tl[old]["beats"][ks[0]][0]
                s2["clip"] = {**sc["clip"], "start": round(max(0.0, t0 - 0.35), 2)}
                s2["decide"] = {**sc["decide"], "differs": f"C 판 — 작동·과정을 보여 주는 이해 박자라 3D 그대로 ({WHY_USER})"}
            else:
                els = {}
                for n in kind:
                    e = dict(a_sc["els"][n])
                    if n == "rule":   # A 판에서는 네 카드 아래 한 줄 글자 — 혼자 서면 비어 보여 카드로
                        e = {"kind": "card", "icon": "hourglass", "label": "잣대: 돈을 넣으면, 다시 넉넉해지기까지 몇 년?", "value": "대신할 것이 있으면 그 시간은 짧아진다", "w": 1200}
                    e.update(PLACE.get(n, {}))
                    els[n] = e
                b_a = a_sc["beats"][ks[0]]   # A 판 박자의 do·at 중 이 카드들만 (숨기기 지시는 뺌)
                beats[0]["do"] = [d for d in b_a.get("do", []) if isinstance(d, str) and d in els]
                beats[0]["at"] = {k_: v for k_, v in (b_a.get("at") or {}).items() if k_ in els}
                s2 = {"type": "motionboard", "label": a_sc.get("label", ""), "title": TITLE.get(kind[0], a_sc.get("title", "")),
                      "els": els, "beats": beats, "chapter": sc.get("chapter"),
                      "decide": {"situation": "point", "pick": "motionboard",
                                 "over": [{"id": "footage", "why_not": f"이름·숫자·일정·전망은 그림으로 연기할 동작이 없음 — 지도처럼 보는 정보는 카드 ({WHY_USER})"}],
                                 "why": "같은 대사의 A 판 카드를 그대로 — 그래픽은 바로 앞뒤의 이해 박자에만",
                                 "intent": "숫자·이름·일정을 한눈에 읽는다", "refs": REFS}}
            out.append(s2)
    for i, s2 in enumerate(out, 1):
        s2["id"] = i
    spec["scenes"] = out
    (B / "02_script/hybrid.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    # 그대로 옮긴 장면의 렌더 결과를 새 번호로 (장면 HTML 에 번호가 없으므로 지문이 같으면 다시 그리지 않음)
    adir = B / "04_assets"
    if (adir / "_shifted_c").exists():   # 두 번 돌려도 캐시는 한 번만 옮김
        print(f"C 판: 장면 {len(out)}개 (캐시는 이미 옮김)")
        return
    tmp = adir / "_shift"
    tmp.mkdir(exist_ok=True)
    for new, old in moved.items():
        if new != old:
            for ext in (".mp4", ".sig"):
                f = adir / f"hb_{old:03d}{ext}"
                if f.exists():
                    shutil.copy2(f, tmp / f"hb_{new:03d}{ext}")
    for f in list(tmp.iterdir()):
        shutil.move(str(f), str(adir / f.name))
    tmp.rmdir()
    (adir / "_shifted_c").write_text("make_c 가 번호만 바뀐 장면의 렌더 캐시를 옮김", encoding="utf-8")
    print(f"C 판: 장면 {len(out)}개 (원래 {n_old}개) · 번호만 바뀐 장면 {sum(1 for n, o in moved.items() if n != o)}개 캐시 옮김")
    print("  다시 그릴 장면:", ",".join(str(i) for i in range(1, len(out) + 1) if i not in moved))


if __name__ == "__main__":
    main()
