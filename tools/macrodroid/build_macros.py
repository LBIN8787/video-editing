"""ytflow 휴대폰 매크로 4개를 MacroDroid 공식 빌더 형식으로 만든다 (docs/80)."""
import json
import sys

TO = sys.argv[1] if len(sys.argv) > 1 else "YOUR_GMAIL@gmail.com"   # 받는 주소: 휴대폰에서 본인 Gmail 로 바꿈
BODY = "{not_app_name} | {not_title} | {notification}"


def email(subject, body):
    return {"m_classType": "SendEmailAction", "m_SIGUID": 0, "m_emailAddress": TO,
            "m_subject": subject, "m_body": body, "sendOption": 0, "useHtml": False}


def notif_macro(name, desc, pkgs, apps, exclude_regex, subject):
    trig = {"m_classType": "NotificationTrigger", "m_SIGUID": 0, "m_option": 0,
            "m_packageNameList": pkgs, "m_applicationNameList": apps,
            "separateTitleAndMessage": True, "matchOptionTitle": 0,
            "matchOptionMessage": 3, "messageContent": exclude_regex, "enableRegex": True,
            "ignoreCase": True, "m_ignoreOngoing": True, "m_supressMultiples": True}
    return wrap(name, desc, [trig], [email(subject, BODY)], [])


def wrap(name, desc, triggers, actions, local_vars):
    m = {"m_name": name, "m_enabled": True, "m_completed": True, "m_GUID": 0, "aiGenerated": 1,
         "m_category": "ytflow", "m_description": desc,
         "m_triggerList": triggers, "m_actionList": actions}
    if local_vars:
        m["localVariables"] = local_vars
    return {"macroExportVersion": 1, "macro": m, "globalVariables": [], "userIcons": None,
            "aiFeedback": "ytflow 소재 수집용 (docs/80). 받는 주소를 본인 Gmail 로 확인하세요."}


MACROS = {
    "x": notif_macro(
        "ytflow X알림 전달",
        "X 앱의 게시물 알림(알림을 켠 CEO·투자자·기관 계정)을 본인 Gmail 로 [X알림] 제목으로 보낸다. 좋아요·팔로우 같은 내 계정 활동 알림은 뺀다.",
        ["com.twitter.android"], ["X"],
        "좋아요|마음에 들어|재게시|리포스트|팔로우|추천|회원님|liked|reposted|followed|recommend",
        "[X알림]"),
    "yt": notif_macro(
        "ytflow 유튜브알림 전달",
        "유튜브 앱의 구독 채널 새 영상 알림을 본인 Gmail 로 [유튜브알림] 제목으로 보낸다. 댓글·좋아요·실시간 채팅 알림은 뺀다.",
        ["com.google.android.youtube"], ["YouTube"],
        "댓글|답글|좋아요|실시간 채팅|추천|comment|replied|liked|Premium|프리미엄",
        "[유튜브알림]"),
    "news": notif_macro(
        "ytflow 뉴스알림 전달",
        "뉴스·증권 앱의 속보 알림을 본인 Gmail 로 [뉴스알림] 제목으로 보낸다. 광고·이벤트 알림은 뺀다. 앱은 트리거에서 더 고를 수 있다.",
        ["com.fusionmedia.investing"], ["Investing.com"],
        "광고|이벤트|쿠폰|혜택|프로모션|할인|sale|promo|Premium|프리미엄",
        "[뉴스알림]"),
    "share": wrap(
        "ytflow 로 보내기",
        "다른 앱에서 링크를 MacroDroid 로 공유하면 한 줄 메모를 묻고, 메모와 링크를 본인 Gmail 로 [링크메모] 제목으로 보낸다.",
        [{"m_classType": "ShareTextTrigger", "m_SIGUID": 0, "textToCheck": "http", "matchOption": 1, "ignoreCase": True}],
        [{"m_classType": "SetVariableAction", "m_SIGUID": 0,
          "m_variable": {"m_name": "memo", "m_type": 2, "isLocalVar": True},
          "m_userPrompt": True, "m_userPromptTitle": "ytflow 메모",
          "m_userPromptMessage": "한 줄 메모 (#시장 #AI #호기심 #역사 #시사 #레퍼)",
          "m_userPromptShowCancel": True, "m_userPromptStopAfterCancel": True, "m_userPromptEmptyAtStart": True},
         email("[링크메모]", "{lv=memo}\n{shared_text}")],
        [{"m_name": "memo", "m_type": 2, "m_stringValue": "", "isLocalVar": True}]),
}

if __name__ == "__main__":
    for k, v in MACROS.items():
        json.dump({"macro_json": json.dumps(v, ensure_ascii=False)}, open(f"m_{k}.json", "w", encoding="utf-8"), ensure_ascii=False)
        print("wrote", f"m_{k}.json")
