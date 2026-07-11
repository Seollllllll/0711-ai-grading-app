import streamlit as st

# ----------------------------------------------------------------------
# [데이터 정의] 각 세트별 필수 키워드 및 오개념/결론 검증 데이터 풀
# ----------------------------------------------------------------------
SCORING_DATA = {
    "set1": {
        "title": "1세트: 사회적 촉진과 사회적 억제 (2~3쪽)",
        "passage": "[기자] 사회적 촉진과 억제를 일상생활에 어떻게 적용할 수 있을까요?\n\n[전문가] 비교적 쉬운 취미 생활이나 큰 노력을 들일 필요가 없는 과제를 할 때는 커피숍이나 도서관에서 하거나 공부 모임을 만드는 것이 효율적일 수 있습니다. 반대로 지나치게 어렵거나 도전이 필요한 과제는 차분하게 혼자 집중하는 시간을 가지는 것이 좋습니다.",
        "q1_keywords": {
            "1": ["쉬운", "낮은", "노력이", "취미"],
            "2": ["혼자", "홀로", "자신", "독립"],
            "3": ["사회적 억제", "사회적억제"]
        },
        "q2_pool": ["쉬운", "취미", "커피숍", "도서관", "모임", "촉진", "어려운", "혼자", "집중", "억제"],
        "q3_keywords": {
            "A_view": ["혼자", "홀로", "독립", "방", "클로즈업", "단독"],
            "B_audio": ["고요", "조용", "무음", "소음 없음", "소리 없음", "미세한", "클래식", "잔잔"],
            "A_effect_ground": ["어렵", "도전", "복잡", "혼자", "집중"],
            "B_effect_ground": ["익숙", "연습", "몰입", "방해 없이", "차분"]
        },
        "misconception": {
            "wrong_association": [("쉬운", "혼자"), ("어려운", "커피숍"), ("어려운", "도서관"), ("쉬운", "억제"), ("어려운", "촉진")],
            "wrong_conclusion": ["집에서", "독서실"]
        }
    },
    "set2": {
        "title": "2세트: 겨울철 불청객 '정전기' (4~5쪽)",
        "passage": "[기자] 겨울철 불청객인 '정전기'란 정확히 무엇인가요?\n\n[전문가] 정전기란 전하가 정지 상태로 있어 그 분포가 시간적으로 변화하지 않는 전기를 말합니다. 실생활 전기가 '흐르는 물'이라면, 정전기는 '높은 곳에 고여 있는 물'입니다. 전압은 매우 높지만, 전하가 이동하지 않고 머물러 있어 위험하지는 않습니다.",
        "q1_keywords": {
            "1": ["고여 있는", "고여있는", "머물러 있는", "고인 물"],
            "2": ["이동하지", "움직이지", "머물러", "정지"],
            "3": ["위험하지", "피해가 없는", "안전"]
        },
        "q2_pool": ["정전기", "전하", "정지", "실생활", "흐르는 물", "고여 있는 물", "위험", "전압"],
        "q3_keywords": {
            "A_view": ["고여", "머물", "정지", "잔잔", "가만히", "댐", "호수"],
            "B_audio": ["무음", "침묵", "소리 없음", "미세한", "고요", "바람 소리"],
            "A_effect_ground": ["이동하지", "머물러", "흐르지"],
            "B_effect_ground": ["위험하지", "피해가 없", "조용"]
        },
        "misconception": {
            "wrong_association": [("정전기", "흐르는"), ("실생활", "고여"), ("정전기", "위험하다")],
            "wrong_conclusion": ["마찰", "습도", "건조"]
        }
    },
    "set3": {
        "title": "3세트: 생성형 인공 지능의 그림 (6~7쪽)",
        "passage": "[전문가] 인간의 작품에는 작가의 고유한 감정이나 철학, 삶의 경험, 세상을 바라보는 관점, 환경 같은 내외부적 요소가 종합적으로 담겨 예술로 볼 수 있습니다. 하지만 인공 지능은 감정도 느끼지 못하고 독자적인 철학이나 이야기가 없기 때문에 예술로 보기는 어렵습니다. 다만, 기존 미술계에 큰 변화를 주고 예술의 범주를 확장할 수 있다는 상징적인 가치를 지닙니다.",
        "q1_keywords": {
            "1": ["로봇", "피겨", "스케이팅", "완벽한 경기"],
            "2": ["감정", "철학", "이야기", "예술로 보기 어렵"],
            "3": ["변화", "확장", "상징"]
        },
        "q2_pool": ["인공 지능", "인공지능", "벨라미", "인간", "예술", "감정", "철학", "경험", "관점", "환경", "올림픽", "로봇"],
        "q3_keywords": {
            "A_view": ["인간", "선수", "작가", "땀", "열정", "고뇌", "노력", "붓질", "작업실"],
            "B_audio": ["풍부", "따뜻", "오케스트라", "숨소리", "환호", "선율", "음악"],
            "A_effect_ground": ["감정", "철학", "경험", "관점", "환경", "종합적"],
            "B_effect_ground": ["울림", "감동"]
        },
        "misconception": {
            "wrong_association": [("인공 지능", "감정"), ("로봇", "울림"), ("인간", "철학이 없다")],
            "wrong_conclusion": ["저작권", "딥러닝", "일자리"]
        }
    }
}

METHOD_MARKERS = {
    "정의": ["이란", "은 ", "는 ", "을 말한다", "뜻한다", "의미한다"],
    "예시": ["예를 들어", "예로는", "처럼", "예가", "들면"],
    "인과": ["때문에", "하므로", "해서", "원인은", "결과", "기 때문에"],
    "분석": ["이루어져", "구성된다", "요소", "부분", "성분"],
    "비교와 대조": ["공통점", "차이점", "반면", "이와 달리", "반대로", "대조적으로", "다르게"],
    "분류와 구분": ["따라", "기준", "나뉘다", "분류", "구분", "묶다"]
}

# ----------------------------------------------------------------------
# [채점 내부 엔진 함수]
# ----------------------------------------------------------------------
def check_method(sentence, method_name):
    if not method_name or method_name not in METHOD_MARKERS:
        return False
    return any(marker in sentence for marker in METHOD_MARKERS[method_name])

def evaluate_q1(set_key, ans1, ans2, ans3):
    cfg = SCORING_DATA[set_key]["q1_keywords"]
    r1 = 2 if any(k in ans1 for k in cfg["1"]) else 0
    r2 = 2 if any(k in ans2 for k in cfg["2"]) else 0
    if set_key == "set3":
        has_ground = any(k in ans2 for k in ["감정", "철학", "이야기"])
        has_conclusion = any(k in ans2 for k in ["아니다", "어렵다", "없다"])
        r2 = 2 if (has_ground and has_conclusion) else (1 if has_ground or has_conclusion else 0)
    r3 = 2 if any(k in ans3 for k in cfg["3"]) else 0
    return r1, r2, r3

def evaluate_q2(set_key, m1, s1, m2, s2):
    if m1 == m2 and m1 != "선택 안 함":
        return 0, ["🔴 [조건 미달] (1)번과 (2)번에 동일한 설명 방법을 중복 사용했습니다. (자동 0점)"]
    pool = SCORING_DATA[set_key]["q2_pool"]
    k1_ok = any(k in s1 for k in pool)
    k2_ok = any(k in s2 for k in pool)
    for wrong_pair in SCORING_DATA[set_key]["misconception"]["wrong_association"]:
        if wrong_pair[0] in s1 and wrong_pair[1] in s1 or wrong_pair[0] in s2 and wrong_pair[1] in s2:
            return 0, [f"🔴 [오개념 탐지] 지문의 핵심 개념 특성을 서로 잘못 연결하여 기술했습니다. ({wrong_pair[0]} ↔ {wrong_pair[1]})"]
    for wrong_con in SCORING_DATA[set_key]["misconception"]["wrong_conclusion"]:
        if wrong_con in s1 or wrong_con in s2:
            return 0, [f"🔴 [결론 왜곡] 지문에 없는 외부 배경지식({wrong_con})을 바탕으로 결론을 내려 감점 처리합니다."]
    score = 0
    logs = []
    if s1.strip():
        if check_method(s1, m1):
            score += 2
            logs.append(f"🟢 (1)번 문장: '{m1}'의 언어적 표지 및 서술 구조가 일치합니다. (+2점)")
        else:
            detected = [k for k, v in METHOD_MARKERS.items() if any(m in s1 for m in v)]
            score += 1 if detected else 0
            logs.append(f"🟡 (1)번 문장: '{detected[0]}' 의미 구조가 내포되어 부분 점수 인정합니다. (+1점)" if detected else "🔴 (1)번 문장: 선택한 설명 방법의 구조적 문맥이 없습니다. (0점)")
    if s2.strip():
        if check_method(s2, m2):
            score += 2
            logs.append(f"🟢 (2)번 문장: '{m2}'의 언어적 표지 및 서술 구조가 일치합니다. (+2점)")
        else:
            detected = [k for k, v in METHOD_MARKERS.items() if any(m in s2 for m in v)]
            score += 1 if detected else 0
            logs.append(f"🟡 (2)번 문장: '{detected[0]}' 의미 구조가 내포되어 부분 점수 인정합니다. (+1점)" if detected else "🔴 (2)번 문장: 선택한 설명 방법의 구조적 문맥이 없습니다. (0점)")
    bonus = 0
    if k1_ok and k2_ok: bonus += 1; logs.append("🟢 [지문 활용] 본문 필수 키워드를 잘 반영했습니다. (+1점)")
    if any(conn in s2 for conn in ["반면", "이와 달리", "반대로", "따라서", "결과적으로", "예를 들어"]): bonus += 1; logs.append("🟢 [논리 연결성] 문장 간 연결 표지가 훌륭합니다. (+1점)")
    return score + bonus, logs

def evaluate_q3(set_key, view, view_eff, audio, audio_eff):
    score = 0
    logs = []
    cfg = SCORING_DATA[set_key]["q3_keywords"]
    if any(k in view for k in cfg["A_view"]): score += 1; logs.append("🟢 [시각 연출] 대조되는 본문 특성이 연출에 반영되었습니다. (+1점)")
    else: logs.append("🔴 [시각 연출] 장면의 고유 특성 묘사가 누락되었습니다. (0점)")
    if any(k in view_eff for k in cfg["A_effect_ground"]):
        score += 2 if any(k in view_eff for k in view.split()) else 1
        logs.append("🟢 [시각 효과] 연출 방식과 본문 기반 목적이 완벽히 연결됩니다. (+2점)" if any(k in view_eff for k in view.split()) else "🟡 [시각 효과] 목적은 타당하나 연출 방식과의 논리 연계가 부족합니다. (+1점)")
    else: logs.append("🔴 [시각 효과] 본문 기반 근거가 없는 주관적 진술입니다. (0점)")
    if any(k in audio for k in cfg["B_audio"]): score += 1; logs.append("🟢 [청각 연출] 오디오 환경 특성이 구체적으로 반영되었습니다. (+1점)")
    else: logs.append("🔴 [청각 연출] 소리 환경 묘사가 누락되었습니다. (0점)")
    if any(k in audio_eff for k in cfg["B_effect_ground"]): score += 2; logs.append("🟢 [청각 효과] 오디오 연출과 본문 핵심 가치가 정확히 부합합니다. (+2점)")
    else: logs.append("🔴 [청각 효과] 본문 기반 근거가 없거나 방향이 왜곡되었습니다. (0점)")
    return score, logs

# ----------------------------------------------------------------------
# [Streamlit 사용자 화면 구현 부]
# ----------------------------------------------------------------------
st.set_page_config(page_title="설명 방법 및 복합양식성 서·논술형 자동 채점기", layout="wide")
st.title("📝 중등 국어 서·논술형 문항 학습 시스템")
st.markdown("---")

# 대단원 세트 선택
selected_set = st.sidebar.selectbox("🎯 학습할 대상을 선택하세요", ["set1", "set2", "set3"], 
                                    format_func=lambda x: SCORING_DATA[x]["title"])

# 지문 상자 상단 고정
st.info(f"📖 **[읽기 자료 지문]**\n\n{SCORING_DATA[selected_set]['passage']}")

# 💡 보내주신 이미지처럼 문항별 탭 생성!
tab1, tab2, tab3 = st.tabs(["📊 1번 빈칸 채우기", "✍️ 2번 설명문 쓰기", "🎬 3번 영상 기획"])

# 초기 세션 상태 설정 (개별 채점 점수 보관용)
if "scores" not in st.session_state:
    st.session_state.scores = {"q1": 0, "q2": 0, "q3": 0}

with tab1:
    st.markdown("### [서·논술형 1] 요약 표 빈칸 채우기")
    # 조건 명시 상자
    with st.container(border=True):
        st.markdown("📌 **<채점 조건>**\n* 본문 읽기 자료에서 알맞은 핵심 요약 단어들을 찾아 쓰세요.\n* 의미가 통하는 유사 표현은 인정되나, 핵심 개념 단어는 정확히 일치해야 합니다.")
    
    ans1 = st.text_input("빈칸 ㉠ (1) 답안 입력", placeholder="여기에 생각한 답을 입력하세요.", key="t_ans1")
    ans2 = st.text_input("빈칸 ㉡ (2) 답안 입력", placeholder="여기에 생각한 답을 입력하세요.", key="t_ans2")
    ans3 = st.text_input("빈칸 ㉢ (3) 답안 입력", placeholder="여기에 생각한 답을 입력하세요.", key="t_ans3")
    
    if st.button("🔍 1번 문항 채점하기"):
        sc1, sc2, sc3 = evaluate_q1(selected_set, ans1, ans2, ans3)
        st.session_state.scores["q1"] = sc1 + sc2 + sc3
        st.metric("1번 취득 점수", f"{st.session_state.scores['q1']} / 6 점")
        st.write(f"- ㉠(1) 결과: {sc1}점 | ㉡(2) 결과: {sc2}점 | ㉢(3) 결과: {sc3}점")

with tab2:
    st.markdown("### [서·논술형 2] 설명문 작성 연습")
    with st.container(border=True):
        st.markdown("📌 **<채점 조건>**\n* 주어진 첫 문장에 이어지도록 (1), (2) 문장을 각각 작성할 것.\n* (1)과 (2)에는 **서로 다른 설명 방법**을 1가지 이상 활용해야 함.\n* 각 문장의 끝에는 사용한 설명 방법 명칭을 반드시 괄호 `( )` 안에 넣어 표기할 것.\n* 오직 **본문 지문의 내용만 활용**해야 하며, 외부 배경지식 개입 시 감점 처리됨.")
        
    c1, c2 = st.columns([1, 3])
    with c1: m1 = st.selectbox("(1) 선택할 설명 방법", ["선택 안 함"] + list(METHOD_MARKERS.keys()), key="tab2_m1")
    with c2: s1 = st.text_area("(1) 작성할 문장", placeholder="조건에 맞는 설명문을 작성해 보세요.", key="tab2_s1")
    
    c3, c4 = st.columns([1, 3])
    with c3: m2 = st.selectbox("(2) 선택할 설명 방법", ["선택 안 함"] + list(METHOD_MARKERS.keys()), key="tab2_m2")
    with c4: s2 = st.text_area("(2) 작성할 문장", placeholder="조건에 맞는 설명문을 작성해 보세요.", key="tab2_s2")
    
    if st.button("🔍 2번 문항 채점하기"):
        q2_score, q2_logs = evaluate_q2(selected_set, m1, s1, m2, s2)
        st.session_state.scores["q2"] = q2_score
        st.metric("2번 취득 점수", f"{st.session_state.scores['q2']} / 6 점")
        for log in q2_logs:
            st.write(log)

with tab3:
    st.markdown("### [서·논술형 3] 영상 기획안 및 매체 효과 서술")
    with st.container(border=True):
        st.markdown("📌 **<채점 조건>**\n* [장면 1]과 대비되는 **[장면 2]**의 연출 계획을 세울 것.\n* 윗글을 바탕으로 대상의 특성이 잘 드러나도록 Ⓐ시각과 Ⓑ청각 연출 계획을 세울 것.\n* 자신이 설정한 연출 요소가 내용을 전달할 때 어떤 효과가 있는지 **반드시 본문 내용을 근거로 포함**하여 서술할 것.")
        
    view = st.text_input("시각 요소 연출 계획(Ⓐ)", placeholder="장면의 화면이나 시각적 연출 계획을 쓰세요.", key="tab3_v")
    view_eff = st.text_area("시각 요소(Ⓐ)의 연출 효과", placeholder="본문 지문을 근거로 어떤 효과를 주는지 쓰세요.", key="tab3_ve")
    
    audio = st.text_input("청각 요소 연출 계획(Ⓑ)", placeholder="소리, 음악, 배경음 등의 청각 연출 계획을 쓰세요.", key="tab3_a")
    audio_eff = st.text_area("청각 요소(Ⓑ)의 연출 효과", placeholder="본문 지문을 근거로 어떤 효과를 주는지 쓰세요.", key="tab3_ae")
    
    if st.button("🔍 3번 문항 채점하기"):
        q3_score, q3_logs = evaluate_q3(selected_set, view, view_eff, audio, audio_eff)
        st.session_state.scores["q3"] = q3_score
        st.metric("3번 취득 점수", f"{st.session_state.scores['q3']} / 6 점")
        for log in q3_logs:
            st.write(log)

# 하단 종합 결과판
st.markdown("---")
grand_total = st.session_state.scores["q1"] + st.session_state.scores["q2"] + st.session_state.scores["q3"]
st.success(f"🏆 현재까지 제출된 문항 종합 누적 점수: **{grand_total}** / 18점")
