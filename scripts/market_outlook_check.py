"""Scheduled comparison of the first script with independent research and rendered speech."""
import importlib.util
import re

GUIDE="""
전망 여부를 판별한다. 제품·기업·정책·기술 변화로 수요, 병목, 마진, 가격, 수주, 전망이 기존 기대와 달라질지를 판단하면 outlook이다. 발언 단순 확인 quote, 순수 원리 principle, 과거 단일 실적 historical만 예외다.
별도 범위 파일에는 {"purpose":"outlook","reason":"이번 질문과 선택 이유","before":["기존 대본의 해설 원문"]}를 쓴다. 기존 대본이 없는 회차라면 심층 대조 전 새로 작성한 최초의 해설 초안을 before에 넣는다. 예외형은 before를 비워도 된다. 기존 대본이 있을 때는 실제 해설 문장을 그대로 쓴다.
전망형은 위키의 기준을 적용해 별도 분석 JSON에 {"question":"구성 질문과 동일","window":"분석 기간","items":[{"sector":"부문","before":"초안 원문","evidence":"추가 확인한 사실","source":"https://...","baseline":"기존 예상과 기준","basis":"forecast 또는 scenario 또는 unknown","driver":"가속 조건","counter":"상쇄·반례","leading":"선행 신호","direction":"accelerate 또는 hold 또는 slow 또는 unknown","unknown":"남은 불확실성","after":"최종 해설 원문"}]}을 쓴다. 자료의 확인 위치는 해당 beat의 proof.locator에 같은 URL로 남긴다. 기준선이 없으면 방향은 unknown이다. 실제 독립 senior는 01_research/factsheet.md에서 URL과 근거 원문을 재확인하고 after가 실제 대본의 해설에 그대로 들어갔는지 확인한다. 위키 기준이나 실물 대조에 결손이 있으면 보완 후 재검수 대상으로 남긴다.
"""

def said(scenes):
    return [" ".join(str(b.get("say","")).split()) for s in scenes for b in s.get("beats",[])]

def included(line,lines):
    text=" ".join(line.split())
    return bool(text) and any(text in s for s in lines)

def audit(lab,video,scope,report,initial=None,final=None,facts=None):
    if not isinstance(scope,dict):
        return ['purpose_missing']
    purpose=scope.get("purpose")
    if not str(scope.get("reason") or "").strip() or purpose not in {"outlook","quote","principle","historical"}:
        return ["purpose_missing"]
    if purpose!="outlook":
        forward=any(b.get("infrastructure_outlook") for b in video["beats"]) or re.search(
            "전망|앞으로|가속|선행|시장 예상|병목이 될|수요가 늘|수요가 커|수주가 늘|기대보다|예상보다|내년|다음 분기",video["question"])
        return ["outlook_classification"] if forward else []
    spec=importlib.util.spec_from_file_location("market_outlook",lab/"orchestration/market_outlook.py")
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    result=module.audit(report)
    if result["status"]!="pass":
        return result["gaps"] or ["outlook_review"]
    gaps=[]
    if report["question"]!=video["question"]:
        gaps.append("question_changed")
    before=scope.get("before")
    if not isinstance(before,list) or not before or any(not isinstance(v,str) or not v.strip() for v in before):
        return ["initial_script_missing"]
    if set(before)!=set(item["before"] for item in report["items"]):
        gaps.append("before_coverage")
    if initial is not None and any(not included(v,said(initial)) for v in before):
        gaps.append("initial_script_mismatch")
    locators=[p["locator"] for b in video["beats"] for p in b.get("proof",[])]
    for i,item in enumerate(report["items"],1):
        if item["before"] not in before:
            gaps.append(f"{i}.before")
        url=item["source"]
        if not any(url in s for s in locators) or (facts is not None and url not in facts):
            gaps.append(f"{i}.source")
        if final is not None and not included(item["after"],said(final)):
            gaps.append(f"{i}.final_script")
    return gaps
