import streamlit as st

# ----------------------------------------------------------------------
# [교사용 마스터 데이터] 문항별 엄격한 채점 조건 및 예상 답안 풀 (PDF 분석 기반)
# ----------------------------------------------------------------------
MASTER_SCORING_DB = {
    "set1": {
        "title": "1세트: 사회적 촉진과 사회적 억제",
        "q1_desc": "[서·논술형 1] 요약 표 빈칸 채우기 (배점: 각 2점, 총 6점)",
        "q1_cond": "• ㉠(1): '쉬운', '낮은', '노력이', '취미' 포함시 인정\n• ㉡(2): '혼자', '홀로', '자신', '독립' 포함시 인정\n• ㉢(3): '사회적 억제'(용어 필수) 일치 시 인정",
        "q1_standards": {
            "1": ["쉬운", "낮은", "노력이", "취미"],
            "2": ["혼자", "홀로", "자신", "독립"],
            "3": ["사회적 억제", "사회적억제"]
        },
        "q2_desc": "[서·논술형 2] 학습 전략 설명문 작성 (배점: 문장당 2점 + 보너스 2점, 총 6점)",
        "q2_cond": "• 조건 1: (1)과 (2)에 서로 다른 설명 방법 사용 및 괄호 표기 필수\n• 조건 2: 허용 방법의 의미(서술 구조)가 담기면 용어 불일치도 1점 부분 인정\n• 조건 3: 오개념(쉬운↔혼자, 어려운↔커피숍) 및 외부 지식 유출 시 0점 처리\n• 조건 4: 결론 방향성 유효성 검증",
        "q2_pool": ["쉬운", "취미", "커피숍", "도서관", "모임", "촉진", "어려운", "혼자", "집중", "억제"],
        "misconception": {
            "wrong_association": [("쉬운", "혼자"), ("어려운", "커피숍"), ("어려운", "도서관"), ("쉬운", "억제"), ("어려운", "촉진")],
            "wrong_conclusion": ["집에서", "독서실"]
        },
        "q3_desc": "[서·논술형 3] 영상 기획안 및 매체 효과 (배점: 연출 각 1점 + 효과 각 2점, 총 6점)",
        "q3_cond": "• 조건 1: [장면 2]에 맞는 시각(Ⓐ)/청각(Ⓑ) 연출 계획 기술\n• 조건 2: 연출 효과 기술 시 반드시 본문 내용(어려운 과제, 혼자 집중 등)을 근거로 포함할 것",
        "q3_standards": {
            "A_view": ["혼자", "홀로", "독립", "방", "클로즈업", "단독"],
            "B_audio": ["고요", "조용", "무음", "소음 없음", "소리 없음", "미세한", "클래식", "잔잔"],
            "A_effect_ground": ["어렵", "도전", "복잡", "혼자", "집중"],
            "B_effect_ground": ["익숙", "연습", "몰입", "방해 없이", "차분"]
        }
    },
    "set2": {
        "title": "2세트: 겨울철 불청객 '정전기'",
        "q1_desc": "[서·논술형 1] 요약 표 빈칸 채우기 (배점: 각 2점, 총 6점)",
        "q1_cond": "• ㉠(1): '고여 있는', '머물러 있는', '고인 물' 포함시 인정\n• ㉡(2): '이동하지', '움직이지', '머물러', '정지' 포함시 인정\n• ㉢(3): '위험하지', '피해가 없는', '안전' 포함시 인정",
        "q1_standards": {
            "1": ["고여 있는", "고여있는", "머물러 있는", "고인 물"],
            "2": ["이동하지", "움직이지", "머물러", "정지"],
            "3": ["위험하지", "피해가 없는", "안전"]
        },
        "q2_desc": "[서·논술형 2] 정전기 특징 설명문 작성 (배점: 문장당 2점 + 보너스 2점, 총 6점)",
        "q2_cond": "• 조건 1: (1)과 (2)에 서로 다른 설명 방법 기술 및 문장 간 논리적 흐름 연결\n• 조건 2: 텍스트에 기반한 문장 구조 검증 (용어가 틀려도 문맥이 맞으면 부분점수)\n• 조건 3: 오개념 및 외부 상식(마찰, 습도 등 지문 외 개념) 차단",
        "q2_pool": ["정전기", "전하", "정지", "실생활", "흐르는 물", "고여 있는 물", "위험", "전압"],
        "misconception": {
            "wrong_association": [("정전기", "흐르는"), ("실생활", "고여"), ("정전기", "위험하다")],
            "wrong_conclusion": ["마찰", "습도", "건조"]
        },
        "q3_desc": "[서·논술형 3] 영상 기획안 및 매체 효과 (배점: 연출 각 1점 + 효과 각 2점, 총 6점)",
        "q3_cond": "• 조건 1: 정전기의 특성(고여 있는 물)이 드러나는 시각/청각 연출\n• 조건 2: 효과 기술 시 본문의 성질(이동하지 않음, 위험하지 않음)이 명확히 연결되어야 함",
        "q3_standards": {
            "A_view": ["고여", "머물", "정지", "잔잔", "가만히", "댐", "호수"],
            "B_audio": ["무음", "침묵", "소리 없음", "미세한", "고요", "바람 소리"],
            "A_effect_ground": ["이동하지", "머물러", "흐르지"],
            "B_effect_ground": ["위험하지", "피해가 없", "조용"]
        }
    },
    "set3": {
        "title": "3세트: 생성형 인공 지능의 그림",
        "q1_desc": "[서·논술형 1] 요약 표 빈칸 채우기 (배점: 각 2점, 총 6점)",
        "q1_cond": "• ㉠(1): '로봇', '피겨', '스케이팅' 비유적 표현 포함\n• ㉡(2): 근거('감정', '철학', '이야기' 부족)와 결론('예술 보기 어렵')이 모두 드러나야 통과\n• ㉢(3): '변화', '확장', '상징적 가치' 포함시 인정",
        "q1_standards": {
            "1": ["로봇", "피겨", "스케이팅", "완벽한 경기"],
            "2": ["감정", "철학", "이야기", "예술로 보기 어렵"],
            "3": ["변화", "확장", "상징"]
        },
        "q2_desc": "[서·논술형 2] 인공지능 예술 시각 설명문 작성 (배점: 문장당 2점 + 보너스 2점, 총 6점)",
        "q2_cond": "• 조건 1: (1), (2) 상이한 설명 기법 및 논리 연결성 검증\n• 조건 2: 오개념(인공지능이 감정이 있다 등) 필터링\n• 조건 3: 외부 시사 이슈(저작권, 일자리 등 지문 외 내용) 차단",
        "q2_pool": ["인공 지능", "인공지능", "벨라미", "인간", "예술", "감정", "철학", "경험", "관점", "환경", "올림픽", "로봇"],
        "misconception": {
            "wrong_association": [("인공 지능", "감정"), ("로봇", "울림"), ("인간", "철학이 없다")],
            "wrong_conclusion": ["저작권", "딥러닝", "일자리"]
        },
        "q3_desc": "[서·논술형 3] 영상 기획안 및 매체 효과 (배점: 연출 각 1점 + 효과 각 2점, 총 6점)",
        "q3_cond": "• 조건 1: 인간 예술의 특성(감정, 울림)이 드러나는 시각/청각 연출 구성\n• 조건 2: 본문 근거(경험, 관점, 종합적 요소)를 포함한 효과 서술 검증",
        "q3_standards": {
            "A_view": ["인간", "선수", "작가", "땀", "열정", "고뇌", "노력", "붓질", "작업실"],
            "B_audio": ["풍부", "따뜻", "오케스트라", "숨소리", "환호", "선율", "음악"],
            "A_effect_ground": ["감정", "철학", "경험", "관점", "환경", "종합적"],
            "B_effect_ground": ["울림", "감동"]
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

def check_method(sentence, method_name):
    if not method_name or method_name not in METHOD_MARKERS: return False
    return any(marker in sentence for marker in METHOD_MARKERS[method_name])

# ----------------------------------------------------------------------
# [Streamlit 교사용 채점 화면 레이아웃]
# ----------------------------------------------------------------------
st.set_page_config(page_title="서·논술형 교사용 원스톱 채점기", layout="wide")
st.title("👩‍🏫 중등 국어 서·논술형 교사용 정밀 채점 시스템")
st.markdown("선생님께서 학생의 답안을 크게 입력하시면, 미리 등록된 기준에 맞춰 점수 계산과 감점 요인을 자동으로 분석합니다.")
st.markdown("---")

# 대단원 세트 선택
selected_set = st.sidebar.selectbox("📂 채점할 문항 세트 선택", ["set1", "set2", "set3"], 
                                    format_func=lambda x: MASTER_SCORING_DB[x]["title"])
cfg = MASTER_SCORING_DB[selected_set]

# 메인 레이아웃: 왼쪽(학생 답안 입력), 오른쪽(채점 조건 가이드 및 실시간 결과)
col_left, col_right = st.columns([4, 3])

with col_left:
    st.subheader("✍️ 학생 제출 답안 입력란")
    
    # 1번 문항 입력
    st.markdown(f"**{cfg['q1_desc']}**")
    ans1 = st.text_input("㉠ (1)번 답안 입력", placeholder="학생이 적은 (1)번 답을 그대로 넣으세요.", key="m_ans1")
    ans2 = st.text_input("㉡ (2)번 답안 입력", placeholder="학생이 적은 (2)번 답을 그대로 넣으세요.", key="m_ans2")
    ans3 = st.text_input("㉢ (3)번 답안 입력", placeholder="학생이 적은 (3)번 답을 그대로 넣으세요.", key="m_ans3")
    
    st.markdown("---")
    
    # 2번 문항 입력
    st.markdown(f"**{cfg['q2_desc']}**")
    c1, c2 = st.columns([1, 3])
    with c1: m1 = st.selectbox("(1) 선택 용어", ["선택 안 함"] + list(METHOD_MARKERS.keys()), key="m_m1")
    with c2: s1 = st.text_area("(1) 서술 문장 전체", placeholder="학생이 작성한 첫 번째 문장을 입력하세요.", key="m_s1", height=70)
    
    c3, c4 = st.columns([1, 3])
    with c3: m2 = st.selectbox("(2) 선택 용어", ["선택 안 함"] + list(METHOD_MARKERS.keys()), key="m_m2")
    with c4: s2 = st.text_area("(2) 서술 문장 전체", placeholder="학생이 작성한 두 번째 문장을 입력하세요.", key="m_s2", height=70)
    
    st.markdown("---")
    
    # 3번 문항 입력
    st.markdown(f"**{cfg['q3_desc']}**")
    view = st.text_input("시각 연출 계획(Ⓐ)", placeholder="학생의 시각 연출 계획 입력", key="m_v")
    view_eff = st.text_area("시각 연출 효과", placeholder="학생의 시각 효과 서술 내용 입력", key="m_ve", height=60)
    audio = st.text_input("청각 연출 계획(Ⓑ)", placeholder="학생의 청각 연출 계획 입력", key="m_a")
    audio_eff = st.text_area("청각 연출 효과", placeholder="학생의 청각 효과 서술 내용 입력", key="m_ae", height=60)

with col_right:
    st.subheader("🔍 실시간 채점 조건 가이드")
    
    with st.expander("📌 1번 채점 조건 보기", expanded=True):
        st.caption(cfg["q1_cond"])
    with st.expander("📌 2번 채점 조건 보기", expanded=True):
        st.caption(cfg["q2_cond"])
    with st.expander("📌 3번 채점 조건 보기", expanded=True):
        st.caption(cfg["q3_cond"])
        
    st.markdown("---")
    
    # 채점 실행 버튼
    if st.button("🚀 입력된 학생 답안 최종 정밀 채점", use_container_width=True):
        st.subheader("📊 자동 채점 결과 리포트")
        
        # --- 1번 채점 계산 ---
        sc1 = 2 if any(k in ans1 for k in cfg["q1_standards"]["1"]) else 0
        sc2 = 2 if any(k in ans2 for k in cfg["q1_standards"]["2"]) else 0
        if selected_set == "set3": # 3세트 결론/근거 방향 교차검증
            has_ground = any(k in ans2 for k in ["감정", "철학", "이야기"])
            has_conclusion = any(k in ans2 for k in ["아니다", "어렵다", "없다"])
            sc2 = 2 if (has_ground and has_conclusion) else (1 if has_ground or has_conclusion else 0)
        sc3 = 2 if any(k in ans3 for k in cfg["q1_standards"]["3"]) else 0
        score_q1 = sc1 + sc2 + sc3
        
        st.markdown(f"**[서·논술형 1]: {score_q1} / 6점**")
        st.write(f"- (1)번 방: {sc1}점 | (2)번 방: {sc2}점 | (3)번 방: {sc3}점")
        
        # --- 2번 채점 계산 ---
        score_q2 = 0
        q2_logs = []
        is_valid = True
        
        if m1 == m2 and m1 != "선택 안 함":
            is_valid = False
            q2_logs.append("❌ [감점] (1)번과 (2)번에 동일한 설명 방법을 중복 기재했습니다. (0점 처리)")
        
        # 오개념 및 결론 체크
        for wp in cfg["misconception"]["wrong_association"]:
            if wp[0] in s1 and wp[1] in s1 or wp[0] in s2 and wp[1] in s2:
                is_valid = False
                q2_logs.append(f"❌ [오개념] 지문 개념 특징 오연결 탐지 ({wp[0]} ↔ {wp[1]})")
        for wc in cfg["misconception"]["wrong_conclusion"]:
            if wc in s1 or wc in s2:
                is_valid = False
                q2_logs.append(f"❌ [결론 오류] 지문 외 외부 지식 유출 적용 감점 ({wc})")
                
        if is_valid:
            if s1.strip():
                if check_method(s1, m1): score_q2 += 2
                else:
                    det = [k for k, v in METHOD_MARKERS.items() if any(m in s1 for m in v)]
                    if det: score_q2 += 1; q2_logs.append(f"⚠️ 1번문장 용어와 구조 불일치, 기법 의미 내포 부분점수 (+1점)")
            if s2.strip():
                if check_method(s2, m2): score_q2 += 2
                else:
                    det = [k for k, v in METHOD_MARKERS.items() if any(m in s2 for m in v)]
                    if det: score_q2 += 1; q2_logs.append(f"⚠️ 2번문장 용어와 구조 불일치, 기법 의미 내포 부분점수 (+1점)")
            
            # 보너스 요소 점증
            k1 = any(k in s1 for k in cfg["q2_pool"])
            k2 = any(k in s2 for k in cfg["q2_pool"])
            if k1 and k2: score_q2 += 1
            if any(c in s2 for c in ["반면", "이와 달리", "반대로", "따라서", "결과적으로", "예를 들어"]): score_q2 += 1
        else:
            score_q2 = 0
            
        st.markdown(f"**[서·논술형 2]: {score_q2} / 6점**")
        for log in q2_logs: st.info(log)
        
        # --- 3번 채점 계산 ---
        score_q3 = 0
        q3_logs = []
        std3 = cfg["q3_standards"]
        
        if any(k in view for k in std3["A_view"]): score_q3 += 1
        else: q3_logs.append("❌ 시각 연출: 지문 대조 속성 누락")
        
        if any(k in view_eff for k in std3["A_effect_ground"]):
            score_q3 += 2 if any(k in view_eff for k in view.split()) else 1
        else: q3_logs.append("❌ 시각 효과: 본문 텍스트 근거 부재")
            
        if any(k in audio for k in std3["B_audio"]): score_q3 += 1
        else: q3_logs.append("❌ 청각 연출: 소리 환경 묘사 누락")
            
        if any(k in audio_eff for k in std3["B_effect_ground"]): score_q3 += 2
        else: q3_logs.append("❌ 청각 효과: 본문 기반 목적성 왜곡")
            
        st.markdown(f"**[서·논술형 3]: {score_q3} / 6점**")
        for log in q3_logs: st.warning(log)
        
        # 최종 총점 표시
        st.markdown("---")
        total = score_q1 + score_q2 + score_q3
        st.success(f"🎯 해당 학생 최종 서·논술형 합산 점수: **{total}** / 18점")
