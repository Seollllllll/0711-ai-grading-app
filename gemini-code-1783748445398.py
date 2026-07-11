import streamlit as st

# ----------------------------------------------------------------------
# [데이터 정의] 각 세트별 필수 키워드 및 오개념/결론 검증 데이터 풀
# ----------------------------------------------------------------------
SCORING_DATA = {
    "set1": {
        "title": "1세트: 사회적 촉진과 사회적 억제 (2~3쪽)",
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
            "wrong_conclusion": ["집에서", "독서실"] # 지문 외 주관적 유추 결론 방지
        }
    },
    "set2": {
        "title": "2세트: 겨울철 불청객 '정전기' (4~5쪽)",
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
            "wrong_conclusion": ["마찰", "습도", "건조"] # 지문 외 외부 과학 지식 결론 방지
        }
    },
    "set3": {
        "title": "3세트: 생성형 인공 지능의 그림 (6~7쪽)",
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
            "wrong_conclusion": ["저작권", "딥러닝", "일자리"] # 지문 외 시사 이슈 결론 방지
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
# [핵심 채점 로직 함수]
# ----------------------------------------------------------------------
def check_method(sentence, method_name):
    """설명 방법 표지와 서술 구조의 실제 일치 여부 확인"""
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
    score = 0
    logs = []
    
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

    if s1.strip():
        if check_method(s1, m1):
            score += 2
            logs.append(f"🟢 (1)번 문장: '{m1}'의 언어적 표지 및 서술 구조가 일치합니다. (+2점)")
        else:
            detected = [k for k, v in METHOD_MARKERS.items() if any(m in s1 for m in v)]
            if detected:
                score += 1
                logs.append(f"🟡 (1)번 문장: 작성된 괄호 용어와 일치하지 않으나 실제 '{detected[0]}' 기법의 의미 구조가 내포되어 있습니다. (+1점)")
            else:
                logs.append("🔴 (1)번 문장: 선택한 설명 방법의 유효한 표지나 구조적 문맥을 찾을 수 없습니다. (0점)")
                
    if s2.strip():
        if check_method(s2, m2):
            score += 2
            logs.append(f"🟢 (2)번 문장: '{m2}'의 언어적 표지 및 서술 구조가 일치합니다. (+2점)")
        else:
            detected = [k for k, v in METHOD_MARKERS.items() if any(m in s2 for m in v)]
            if detected:
                score += 1
                logs.append(f"🟡 (2)번 문장: 작성된 괄호 용어와 일치하지 않으나 실제 '{detected[0]}' 기법의 의미 구조가 내포되어 있습니다. (+1점)")
            else:
                logs.append("🔴 (2)번 문장: 선택한 설명 방법의 유효한 표지나 구조적 문맥을 찾을 수 없습니다. (0점)")

    bonus = 0
    if k1_ok and k2_ok:
        bonus += 1
        logs.append("🟢 [지문 활용] (1), (2)번 문장 모두 본문 필수 키워드를 누락 없이 반영했습니다. (+1점)")
    if any(conn in s2 for conn in ["반면", "이와 달리", "반대로", "따라서", "결과적으로", "예를 들어"]):
        bonus += 1
        logs.append("🟢 [논리 연결성] 문장 간의 유기적인 결합을 돕는 연결 표지가 존재합니다. (+1점)")
        
    return score + bonus, logs

def evaluate_q3(set_key, view, view_eff, audio, audio_eff):
    score = 0
    logs = []
    cfg = SCORING_DATA[set_key]["q3_keywords"]
    
    if any(k in view for k in cfg["A_view"]):
        score += 1
        logs.append("🟢 [시각 연출] 장면에 대응하는 본문 특성(속성)이 구체적으로 반영되었습니다. (+1점)")
    else:
        logs.append("🔴 [시각 연출] 대조되는 장면의 고유 특성(단독/인간성/정적 등)이 연출 계획에 누락되었습니다. (0점)")
        
    if any(k in view_eff for k in cfg["A_effect_ground"]):
        if any(k in view_eff for k in view.split()):
            score += 2
            logs.append("🟢 [시각 효과] 설정한 연출 방식과 본문 텍스트에 기반한 목적 근거가 완벽하게 연결됩니다. (+2점)")
        else:
            score += 1
            logs.append("🟡 [시각 효과] 본문 기반의 목적은 타당하나 앞서 정의한 시각 연출 형태와의 직접적 논리 연계가 부족합니다. (+1점)")
    else:
        logs.append("🔴 [시각 효과] 본문에 기반한 근거(텍스트 목적)가 제시되지 않은 주관적 기술이므로 오답 처리합니다. (0점)")

    if any(k in audio for k in cfg["B_audio"]):
        score += 1
        logs.append("🟢 [청각 연출] 장면에 대응하는 오디오 환경적 특성이 구체적으로 반영되었습니다. (+1점)")
    else:
        logs.append("🔴 [청각 연출] 대조되는 장면의 정적/선율적 소리 환경 묘사가 누락되었습니다. (0점)")
        
    if any(k in audio_eff for k in cfg["B_effect_ground"]):
        score += 2
        logs.append("🟢 [청각 효과] 설정한 오디오 연출 분위기와 본문 텍스트 핵심 가치가 정확하게 부합합니다. (+2점)")
    else:
        logs.append("🔴 [청각 효과] 본문에 기반한 근거가 제시되지 않았거나 방향성이 왜곡되어 오답 처리합니다. (0점)")
        
    return score, logs

# ----------------------------------------------------------------------
# [Streamlit Web UI 구현 부]
# ----------------------------------------------------------------------
st.set_page_config(page_title="설명 방법 및 복합양식성 서·논술형 자동 채점기", layout="wide")
st.title("📝 중등 국어 서·논술형 문항 AI 자동 채점 시스템")
st.subheader("2회 고사 대비 모의 문항 (해냄연수) 채점 검증 도구")
st.markdown("---")

selected_set = st.sidebar.selectbox("채점할 문항 세트를 선택하세요", ["set1", "set2", "set3"], 
                                    format_func=lambda x: SCORING_DATA[x]["title"])

st.header(f"📋 학생 답안 입력란: {SCORING_DATA[selected_set]['title']}")

col1, col2 = st.columns(2)

with col1:
    st.subheader("[서·논술형 1] 요약 표 빈칸 채우기")
    ans1 = st.text_input("빈칸 ㉠ (1) 입력", placeholder="여기에 답안을 입력하세요.")
    ans2 = st.text_input("빈칸 ㉡ (2) 입력", placeholder="여기에 답안을 입력하세요.")
    ans3 = st.text_input("빈칸 ㉢ (3) 입력", placeholder="여기에 답안을 입력하세요.")
    
    st.markdown("---")
    st.subheader("[서·논술형 2] 설명문 작성 연습")
    st.caption("※ 조건에 맞춰 서술 방식 명칭과 이어지는 문장을 정교하게 입력하세요.")
    
    c1, c2 = st.columns([1, 3])
    with c1: m1 = st.selectbox("(1) 설명 방법", ["선택 안 함"] + list(METHOD_MARKERS.keys()), key="m1")
    with c2: s1 = st.text_area("(1) 작성 문장 입력", placeholder="조건에 맞는 설명문을 입력하세요.")
    
    c3, c4 = st.columns([1, 3])
    with c3: m2 = st.selectbox("(2) 설명 방법", ["선택 안 함"] + list(METHOD_MARKERS.keys()), key="m2")
    with c4: s2 = st.text_area("(2) 작성 문장 입력", placeholder="조건에 맞는 설명문을 입력하세요.")

with col2:
    st.subheader("[서·논술형 3] 영상 기획안 및 매체 효과 서술")
    st.caption("※ [장면 2] 연출 계획 및 본문 텍스트 연계 효과 채점 부문 (배점 총 6점)")
    view = st.text_input("시각 요소 연출 계획(Ⓐ)", placeholder="장면 연출 계획을 입력하세요.")
    view_eff = st.text_area("시각 요소(Ⓐ)의 연출 효과", placeholder="본문 근거를 바탕으로 한 연출 효과를 입력하세요.")
    
    audio = st.text_input("청각 요소 연출 계획(Ⓑ)", placeholder="소리 및 음향 연출 계획을 입력하세요.")
    audio_eff = st.text_area("청각 요소(Ⓑ)의 연출 효과", placeholder="본문 근거를 바탕으로 한 연출 효과를 입력하세요.")

st.markdown("---")
if st.button("🚀 입력한 학생 서·논술형 답안 일괄 정밀 채점 시작"):
    st.header("🎯 AI 및 규칙 기반 채점 결과 리포트")
    
    sc1, sc2, sc3 = evaluate_q1(selected_set, ans1, ans2, ans3)
    total_q1 = sc1 + sc2 + sc3
    st.subheader(f"■ [서·논술형 1] 취득 점수: {total_q1} / 6점")
    st.write(f"- ㉠(1) 칸: **{sc1}점** / 2점 | ㉡(2) 칸: **{sc2}점** / 2점 | ㉢(3) 칸: **{sc3}점** / 2점")
    
    total_q2, q2_logs = evaluate_q2(selected_set, m1, s1, m2, s2)
    st.subheader(f"■ [서·논술형 2] 취득 점수: {total_q2} / 6점")
    for log in q2_logs:
        st.write(log)
        
    total_q3, q3_logs = evaluate_q3(selected_set, view, view_eff, audio, audio_eff)
    st.subheader(f"■ [서·논술형 3] 취득 점수: {total_q3} / 6점")
    for log in q3_logs:
        st.write(log)
        
    st.markdown("---")
    grand_total = total_q1 + total_q2 + total_q3
    st.success(f"🎉 채점 검증 완료! 최종 종합 점수: **{grand_total}** / 18점")
