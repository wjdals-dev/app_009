import streamlit as st

# 1. 페이지 설정 (비율 유지를 위해 layout="wide"로 설정)
st.set_page_config(page_title="모임 회비 관리 계산기", layout="wide")

# --- CSS: 목표 이미지 디자인 100% 완벽 재현 ---
st.markdown("""
    <style>
    /* 전체 배경색 흰색 고정 */
    .stApp { background-color: white; }
    
    /* 제목 및 설명 스타일 조정 */
    h1 { font-size: 28px !important; font-weight: bold; color: #31333F; margin-bottom: 5px; }
    .stMarkdown p { font-size: 15px !important; color: #555; margin-top: 0; }

    /* 입력 도구(number_input) 테두리 스타일 조정 (매우 연한 회색) */
    div[data-baseweb="input"] {
        border: 1px solid #e6e6e6 !important;
        border-radius: 4px !important;
        background-color: white !important;
    }
    /* 입력 도구 라벨 스타일 (작게, 연하게) */
    .stNumberInput label { font-size: 14px !important; color: #555; font-weight: normal; margin-bottom: 2px; }

    /* 슬라이더(tip) 주황색 게이지 */
    div[data-baseweb="slider"] > div:first-child > div:first-child {
        background-color: #FF7F27 !important;
    }
    /* 슬라이더 핸들(동그라미) 스타일 */
    div[role="slider"] {
        background-color: #FF7F27 !important;
        border: 1px solid #FF7F27 !important;
    }
    /* 슬라이더 라벨 스타일 */
    .stSlider label { font-size: 14px !important; color: #555; margin-bottom: 2px; }

    /* Clear 버튼 (연회색, 검은 글씨) */
    div.stButton > button:first-child {
        background-color: #E0E0E0 !important;
        color: #31333F !important;
        border: none !important;
        border-radius: 4px !important;
        font-size: 16px !important;
        font-weight: bold !important;
        height: 48px;
    }

    /* Submit 버튼 (주황색, 흰 글씨) */
    div.stButton > button:last-child {
        background-color: #FF7F27 !important;
        color: white !important;
        border: none !important;
        border-radius: 4px !important;
        font-size: 16px !important;
        font-weight: bold !important;
        height: 48px;
    }

    /* 결과 표시창 박스 스타일 (입력창과 완벽하게 동일하게!) */
    .result-field-box {
        border: 1px solid #e6e6e6;
        border-radius: 4px;
        padding: 12px 16px;
        background-color: #fcfcfc;
        font-size: 24px !important;
        font-weight: bold;
        color: #31333F;
    }
    /* 결과창 라벨 스타일 (작게, 연하게) */
    .result-field-label {
        font-size: 14px !important;
        color: #555;
        margin-bottom: 4px;
    }

    </style>
    """, unsafe_allow_html=True)

# 2. 제목 및 설명
st.title("모임 회비 관리 계산기")
st.write("총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액