# 오늘 뭐 먹지? - 사용자 맞춤형 배달 메뉴 추천 웹앱
# 실행: streamlit run streamlit_app.py
# 배달비는 제외하며, 메뉴 가격은 과제용 예시 가격입니다.

import math
import random
import streamlit as st

st.set_page_config(
    page_title="오늘 뭐 먹지?",
    page_icon="🍽️",
    layout="centered",
)

# 차분하고 따뜻한 분위기의 디자인: 크림색 배경 + 은은한 세이지 그린 포인트
st.markdown(
    """
    <style>
    :root {
        --warm-bg: #F6F5EF;
        --surface: #FFFEFA;
        --ink: #2F3B32;
        --muted: #73796F;
        --sage: #5E765F;
        --sage-dark: #49634B;
        --line: #E5E4D9;
        --soft-sage: #EEF2EA;
    }

    .stApp {
        background: var(--warm-bg);
        color: var(--ink);
    }

    [data-testid="stHeader"] {
        background: rgba(246, 245, 239, 0.92);
    }

    [data-testid="stMainBlockContainer"] {
        padding-top: 2.2rem;
        padding-bottom: 3rem;
        max-width: 920px;
    }

    h1, h2, h3 {
        color: var(--ink) !important;
        letter-spacing: -0.025em;
    }

    h1 {
        font-weight: 750 !important;
    }

    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li,
    .stCaption {
        color: var(--muted);
    }

    [data-testid="stForm"],
    [data-testid="stExpander"],
    [data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(255, 254, 250, 0.88);
        border: 1px solid var(--line) !important;
        border-radius: 16px !important;
    }

    [data-testid="stForm"] {
        padding: 1.1rem 1.15rem 0.7rem;
    }

    [data-testid="stExpander"] {
        overflow: hidden;
    }

    [data-testid="stExpander"] summary {
        color: var(--ink);
    }

    [data-baseweb="input"] > div,
    [data-baseweb="select"] > div,
    [data-testid="stNumberInput"] button {
        background: var(--surface) !important;
        border-color: #D9DED3 !important;
        border-radius: 10px !important;
    }

    [data-baseweb="input"] input,
    [data-baseweb="select"] input {
        color: var(--ink) !important;
    }

    /* 기본 버튼 모양 */
    div[data-testid="stButton"] > button,
    div[data-testid="stFormSubmitButton"] > button {
        border-radius: 11px !important;
        min-height: 2.7rem !important;
        font-weight: 650 !important;
        border: 1px solid #D8DED4 !important;
        transition: background 120ms ease, border-color 120ms ease;
        opacity: 1 !important;
    }

    /* 주요 동작 버튼: 버튼 자체와 내부 텍스트를 모두 흰색으로 고정 */
    .stApp div[data-testid="stButton"] > button[kind="primary"],
    .stApp div[data-testid="stButton"] > button[data-testid="stBaseButton-primary"],
    .stApp div[data-testid="stFormSubmitButton"] > button[kind="primary"],
    .stApp button[kind="primary"],
    .stApp button[data-testid="stBaseButton-primary"] {
        background: #5E765F !important;
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        border: 1px solid #5E765F !important;
        opacity: 1 !important;
        filter: none !important;
        box-shadow: none !important;
    }

    .stApp div[data-testid="stButton"] > button[kind="primary"] *,
    .stApp div[data-testid="stButton"] > button[data-testid="stBaseButton-primary"] *,
    .stApp div[data-testid="stFormSubmitButton"] > button[kind="primary"] *,
    .stApp button[kind="primary"] *,
    .stApp button[data-testid="stBaseButton-primary"] *,
    .stApp button[kind="primary"] p,
    .stApp button[data-testid="stBaseButton-primary"] p {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        opacity: 1 !important;
        filter: none !important;
    }

    /* 비활성 상태에서도 라벨이 흐려지지 않도록 처리 */
    .stApp button[kind="primary"]:disabled,
    .stApp button[data-testid="stBaseButton-primary"]:disabled {
        background: #5E765F !important;
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        opacity: 1 !important;
        cursor: not-allowed;
    }

    .stApp button[kind="primary"]:disabled *,
    .stApp button[data-testid="stBaseButton-primary"]:disabled * {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        opacity: 1 !important;
    }

    /* 마우스를 올리면 조금 더 진한 녹색 */
    .stApp button[kind="primary"]:hover:not(:disabled),
    .stApp button[data-testid="stBaseButton-primary"]:hover:not(:disabled) {
        background: #49634B !important;
        border-color: #49634B !important;
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
    }

    .stApp div[data-testid="stButton"] > button:not([kind="primary"]):hover {
        border-color: var(--sage) !important;
        color: var(--sage-dark) !important;
        background: var(--soft-sage) !important;
    }

    /* 근접 메뉴의 '예, 조건 변경' 버튼: 밝은 배경 + 진한 글씨로 고정 */
    .stApp [class*="st-key-nearby_accept_button_light"] button,
    .stApp [class*="st-key-nearby_accept_button_light"] button:hover,
    .stApp [class*="st-key-nearby_accept_button_light"] button:focus,
    .stApp [class*="st-key-nearby_accept_button_light"] button:active {
        background: #FFFEFA !important;
        background-color: #FFFEFA !important;
        color: #26382B !important;
        -webkit-text-fill-color: #26382B !important;
        border: 2px solid #49634B !important;
        opacity: 1 !important;
        filter: none !important;
        box-shadow: none !important;
        text-shadow: none !important;
    }

    .stApp [class*="st-key-nearby_accept_button_light"] button *,
    .stApp [class*="st-key-nearby_accept_button_light"] button p,
    .stApp [class*="st-key-nearby_accept_button_light"] button span,
    .stApp [class*="st-key-nearby_accept_button_light"] button div {
        color: #26382B !important;
        -webkit-text-fill-color: #26382B !important;
        opacity: 1 !important;
        filter: none !important;
        text-shadow: none !important;
    }

    .stApp [class*="st-key-nearby_accept_button_light"] button:disabled,
    .stApp [class*="st-key-nearby_accept_button_light"] button:disabled * {
        background: #FFFEFA !important;
        background-color: #FFFEFA !important;
        color: #26382B !important;
        -webkit-text-fill-color: #26382B !important;
        opacity: 1 !important;
    }

    [data-testid="stAlert"] {
        border-radius: 12px;
        border: 1px solid var(--line);
    }

    [data-testid="stMetric"] {
        background: var(--soft-sage);
        border: 1px solid #E1E8DD;
        border-radius: 12px;
        padding: 0.8rem 0.9rem;
    }

    [data-testid="stMetricLabel"] p {
        color: var(--muted) !important;
    }

    [data-testid="stMetricValue"] {
        color: var(--ink) !important;
    }

    hr {
        border-color: var(--line);
    }

    a {
        color: var(--sage-dark) !important;
    }

    /* 작은 화면에서는 좌우 여백을 줄여 입력 영역을 넉넉하게 표시 */
    @media (max-width: 640px) {
        [data-testid="stMainBlockContainer"] {
            padding-left: 1rem;
            padding-right: 1rem;
            padding-top: 1.3rem;
        }
        [data-testid="stForm"] {
            padding: 0.8rem 0.7rem 0.5rem;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

MENUS = [{'name': '김밥',
  'category': '분식',
  'food_type': '밥류',
  'min_price': 3500,
  'max_price': 5000,
  'spice': 1,
  'base_people': 1},
 {'name': '떡볶이',
  'category': '분식',
  'food_type': None,
  'min_price': 7000,
  'max_price': 9500,
  'spice': 3,
  'base_people': 1},
 {'name': '짜장면',
  'category': '중식',
  'food_type': '면류',
  'min_price': 7500,
  'max_price': 10000,
  'spice': 1,
  'base_people': 1},
 {'name': '짬뽕',
  'category': '중식',
  'food_type': '면류',
  'min_price': 9000,
  'max_price': 12000,
  'spice': 3,
  'base_people': 1},
 {'name': '계란볶음밥',
  'category': '중식',
  'food_type': '밥류',
  'min_price': 8000,
  'max_price': 10000,
  'spice': 1,
  'base_people': 1},
 {'name': '김치볶음밥',
  'category': '한식',
  'food_type': '밥류',
  'min_price': 8000,
  'max_price': 10000,
  'spice': 2,
  'base_people': 1},
 {'name': '불고기덮밥',
  'category': '한식',
  'food_type': '밥류',
  'min_price': 10000,
  'max_price': 13500,
  'spice': 1,
  'base_people': 1},
 {'name': '제육덮밥',
  'category': '한식',
  'food_type': '밥류',
  'min_price': 9000,
  'max_price': 12500,
  'spice': 3,
  'base_people': 1},
 {'name': '비빔밥',
  'category': '한식',
  'food_type': '밥류',
  'min_price': 10000,
  'max_price': 13000,
  'spice': 2,
  'base_people': 1},
 {'name': '김치찌개 백반',
  'category': '한식',
  'food_type': '국물류',
  'min_price': 9000,
  'max_price': 11500,
  'spice': 2,
  'base_people': 1},
 {'name': '순두부찌개',
  'category': '한식',
  'food_type': '국물류',
  'min_price': 9000,
  'max_price': 12000,
  'spice': 2,
  'base_people': 1},
 {'name': '국밥',
  'category': '한식',
  'food_type': '국물류',
  'min_price': 9000,
  'max_price': 12500,
  'spice': 1,
  'base_people': 1},
 {'name': '칼국수',
  'category': '한식',
  'food_type': '면류',
  'min_price': 9500,
  'max_price': 12000,
  'spice': 1,
  'base_people': 1},
 {'name': '냉면',
  'category': '한식',
  'food_type': '면류',
  'min_price': 12000,
  'max_price': 14500,
  'spice': 1,
  'base_people': 1},
 {'name': '우동',
  'category': '일식',
  'food_type': '면류',
  'min_price': 8000,
  'max_price': 10000,
  'spice': 1,
  'base_people': 1},
 {'name': '라멘',
  'category': '일식',
  'food_type': '면류',
  'min_price': 10000,
  'max_price': 14500,
  'spice': 1,
  'base_people': 1},
 {'name': '쌀국수',
  'category': None,
  'food_type': '면류',
  'min_price': 11000,
  'max_price': 14500,
  'spice': 1,
  'base_people': 1},
 {'name': '마라탕',
  'category': '중식',
  'food_type': '국물류',
  'min_price': 12000,
  'max_price': 17000,
  'spice': 4,
  'base_people': 1},
 {'name': '돈까스',
  'category': '일식',
  'food_type': '고기류',
  'min_price': 11000,
  'max_price': 15000,
  'spice': 1,
  'base_people': 1},
 {'name': '초밥 세트',
  'category': '일식',
  'food_type': '밥류',
  'min_price': 15000,
  'max_price': 22000,
  'spice': 1,
  'base_people': 1},
 {'name': '햄버거 세트',
  'category': '패스트푸드',
  'food_type': '간편식류',
  'min_price': 8500,
  'max_price': 12000,
  'spice': 1,
  'base_people': 1},
 {'name': '토마토 파스타',
  'category': '양식',
  'food_type': '면류',
  'min_price': 13000,
  'max_price': 17000,
  'spice': 1,
  'base_people': 1},
 {'name': '크림 파스타',
  'category': '양식',
  'food_type': '면류',
  'min_price': 14000,
  'max_price': 18000,
  'spice': 1,
  'base_people': 1},
 {'name': '카레라이스',
  'category': '일식',
  'food_type': '밥류',
  'min_price': 9000,
  'max_price': 11000,
  'spice': 1,
  'base_people': 1},
 {'name': '회덮밥',
  'category': None,
  'food_type': '밥류',
  'min_price': 11000,
  'max_price': 15500,
  'spice': 2,
  'base_people': 1},
 {'name': '삼계탕',
  'category': '한식',
  'food_type': '국물류',
  'min_price': 18000,
  'max_price': 24000,
  'spice': 1,
  'base_people': 1},
 {'name': '고기만두',
  'category': '분식',
  'food_type': '간편식류',
  'min_price': 5500,
  'max_price': 9000,
  'spice': 1,
  'base_people': 1},
 {'name': '김치만두',
  'category': '분식',
  'food_type': '간편식류',
  'min_price': 5500,
  'max_price': 9000,
  'spice': 2,
  'base_people': 1},
 {'name': '후라이드 치킨 한 마리',
  'category': '패스트푸드',
  'food_type': '고기류',
  'min_price': 21000,
  'max_price': 27000,
  'spice': 1,
  'base_people': 2},
 {'name': '후라이드 닭강정 소 사이즈',
  'category': '패스트푸드',
  'food_type': '고기류',
  'min_price': 12000,
  'max_price': 16000,
  'spice': 1,
  'base_people': 1},
 {'name': '양념 닭강정 소 사이즈',
  'category': '패스트푸드',
  'food_type': '고기류',
  'min_price': 13000,
  'max_price': 17000,
  'spice': 2,
  'base_people': 1},
 {'name': '피자 M',
  'category': '패스트푸드',
  'food_type': '간편식류',
  'min_price': 18000,
  'max_price': 24000,
  'spice': 1,
  'base_people': 2},
 {'name': '피자 L',
  'category': '패스트푸드',
  'food_type': '간편식류',
  'min_price': 24000,
  'max_price': 32000,
  'spice': 1,
  'base_people': 3},
 {'name': '찜닭',
  'category': '한식',
  'food_type': '고기류',
  'min_price': 25000,
  'max_price': 34000,
  'spice': 2,
  'base_people': 2},
 {'name': '닭볶음탕',
  'category': '한식',
  'food_type': '고기류',
  'min_price': 25000,
  'max_price': 34000,
  'spice': 3,
  'base_people': 2},
 {'name': '족발·보쌈',
  'category': '한식',
  'food_type': '고기류',
  'min_price': 28000,
  'max_price': 39000,
  'spice': 1,
  'base_people': 2},
 {'name': '탕수육 소 사이즈',
  'category': '중식',
  'food_type': '고기류',
  'min_price': 14000,
  'max_price': 19000,
  'spice': 1,
  'base_people': 2},
 {'name': '참치김치덮밥',
  'category': '한식',
  'food_type': '밥류',
  'min_price': 9500,
  'max_price': 12500,
  'spice': 2,
  'base_people': 1},
 {'name': '오징어덮밥',
  'category': '한식',
  'food_type': '밥류',
  'min_price': 10500,
  'max_price': 14000,
  'spice': 3,
  'base_people': 1},
 {'name': '잔치국수',
  'category': '한식',
  'food_type': '면류',
  'min_price': 8000,
  'max_price': 10000,
  'spice': 1,
  'base_people': 1},
 {'name': '비빔국수',
  'category': '한식',
  'food_type': '면류',
  'min_price': 9000,
  'max_price': 11000,
  'spice': 3,
  'base_people': 1},
 {'name': '된장찌개',
  'category': '한식',
  'food_type': '국물류',
  'min_price': 9000,
  'max_price': 11500,
  'spice': 1,
  'base_people': 1},
 {'name': '육개장',
  'category': '한식',
  'food_type': '국물류',
  'min_price': 10000,
  'max_price': 13500,
  'spice': 3,
  'base_people': 1},
 {'name': '갈비탕',
  'category': '한식',
  'food_type': '국물류',
  'min_price': 14500,
  'max_price': 19000,
  'spice': 1,
  'base_people': 1},
 {'name': '닭갈비',
  'category': '한식',
  'food_type': '고기류',
  'min_price': 24500,
  'max_price': 31000,
  'spice': 3,
  'base_people': 2},
 {'name': '소불고기',
  'category': '한식',
  'food_type': '고기류',
  'min_price': 22000,
  'max_price': 31000,
  'spice': 1,
  'base_people': 2},
 {'name': '떡갈비 도시락',
  'category': '한식',
  'food_type': '밥류',
  'min_price': 10000,
  'max_price': 13500,
  'spice': 1,
  'base_people': 1},
 {'name': '불닭볶음',
  'category': '한식',
  'food_type': '고기류',
  'min_price': 20000,
  'max_price': 26500,
  'spice': 5,
  'base_people': 1},
 {'name': '소고기무국',
  'category': '한식',
  'food_type': '국물류',
  'min_price': 10000,
  'max_price': 13500,
  'spice': 1,
  'base_people': 1},
 {'name': '새우볶음밥',
  'category': '중식',
  'food_type': '밥류',
  'min_price': 9000,
  'max_price': 12500,
  'spice': 1,
  'base_people': 1},
 {'name': '마파두부덮밥',
  'category': '중식',
  'food_type': '밥류',
  'min_price': 10000,
  'max_price': 13500,
  'spice': 3,
  'base_people': 1},
 {'name': '잡채밥',
  'category': '중식',
  'food_type': '밥류',
  'min_price': 9500,
  'max_price': 12500,
  'spice': 1,
  'base_people': 1},
 {'name': '간짜장',
  'category': '중식',
  'food_type': '면류',
  'min_price': 8500,
  'max_price': 11000,
  'spice': 1,
  'base_people': 1},
 {'name': '볶음짬뽕',
  'category': '중식',
  'food_type': '면류',
  'min_price': 10000,
  'max_price': 13000,
  'spice': 3,
  'base_people': 1},
 {'name': '울면',
  'category': '중식',
  'food_type': '면류',
  'min_price': 9000,
  'max_price': 12500,
  'spice': 1,
  'base_people': 1},
 {'name': '산라탕',
  'category': '중식',
  'food_type': '국물류',
  'min_price': 11000,
  'max_price': 15500,
  'spice': 3,
  'base_people': 1},
 {'name': '깐풍기',
  'category': '중식',
  'food_type': '고기류',
  'min_price': 20000,
  'max_price': 28000,
  'spice': 2,
  'base_people': 2},
 {'name': '유린기',
  'category': '중식',
  'food_type': '고기류',
  'min_price': 20000,
  'max_price': 28000,
  'spice': 1,
  'base_people': 2},
 {'name': '고추잡채',
  'category': '중식',
  'food_type': '고기류',
  'min_price': 20000,
  'max_price': 29000,
  'spice': 1,
  'base_people': 2},
 {'name': '군만두',
  'category': '중식',
  'food_type': '간편식류',
  'min_price': 7000,
  'max_price': 10000,
  'spice': 1,
  'base_people': 1},
 {'name': '마라샹궈',
  'category': '중식',
  'food_type': '고기류',
  'min_price': 17000,
  'max_price': 24000,
  'spice': 4,
  'base_people': 1},
 {'name': '규동',
  'category': '일식',
  'food_type': '밥류',
  'min_price': 10000,
  'max_price': 13500,
  'spice': 1,
  'base_people': 1},
 {'name': '가츠동',
  'category': '일식',
  'food_type': '밥류',
  'min_price': 11000,
  'max_price': 14500,
  'spice': 1,
  'base_people': 1},
 {'name': '연어덮밥',
  'category': '일식',
  'food_type': '밥류',
  'min_price': 15000,
  'max_price': 19000,
  'spice': 1,
  'base_people': 1},
 {'name': '소바',
  'category': '일식',
  'food_type': '면류',
  'min_price': 10000,
  'max_price': 13500,
  'spice': 1,
  'base_people': 1},
 {'name': '야끼소바',
  'category': '일식',
  'food_type': '면류',
  'min_price': 11000,
  'max_price': 14500,
  'spice': 1,
  'base_people': 1},
 {'name': '탄탄멘',
  'category': '일식',
  'food_type': '면류',
  'min_price': 11000,
  'max_price': 14500,
  'spice': 3,
  'base_people': 1},
 {'name': '매운 탄탄멘',
  'category': '일식',
  'food_type': '면류',
  'min_price': 12500,
  'max_price': 15500,
  'spice': 5,
  'base_people': 1},
 {'name': '미소된장국',
  'category': '일식',
  'food_type': '국물류',
  'min_price': 5500,
  'max_price': 9000,
  'spice': 1,
  'base_people': 1},
 {'name': '규카츠',
  'category': '일식',
  'food_type': '고기류',
  'min_price': 17000,
  'max_price': 22000,
  'spice': 1,
  'base_people': 1},
 {'name': '가라아게',
  'category': '일식',
  'food_type': '고기류',
  'min_price': 13500,
  'max_price': 18000,
  'spice': 1,
  'base_people': 2},
 {'name': '타코야끼',
  'category': '일식',
  'food_type': '간편식류',
  'min_price': 7000,
  'max_price': 10000,
  'spice': 1,
  'base_people': 1},
 {'name': '리조또',
  'category': '양식',
  'food_type': '밥류',
  'min_price': 12500,
  'max_price': 16500,
  'spice': 1,
  'base_people': 1},
 {'name': '필라프',
  'category': '양식',
  'food_type': '밥류',
  'min_price': 11000,
  'max_price': 15500,
  'spice': 1,
  'base_people': 1},
 {'name': '알리오올리오',
  'category': '양식',
  'food_type': '면류',
  'min_price': 11000,
  'max_price': 15500,
  'spice': 1,
  'base_people': 1},
 {'name': '로제파스타',
  'category': '양식',
  'food_type': '면류',
  'min_price': 14000,
  'max_price': 18000,
  'spice': 1,
  'base_people': 1},
 {'name': '매콤크림파스타',
  'category': '양식',
  'food_type': '면류',
  'min_price': 13500,
  'max_price': 18000,
  'spice': 3,
  'base_people': 1},
 {'name': '양송이스프',
  'category': '양식',
  'food_type': '국물류',
  'min_price': 7000,
  'max_price': 10000,
  'spice': 1,
  'base_people': 1},
 {'name': '함박스테이크',
  'category': '양식',
  'food_type': '고기류',
  'min_price': 13500,
  'max_price': 19000,
  'spice': 1,
  'base_people': 1},
 {'name': '스테이크',
  'category': '양식',
  'food_type': '고기류',
  'min_price': 25000,
  'max_price': 36000,
  'spice': 1,
  'base_people': 2},
 {'name': '샌드위치',
  'category': '패스트푸드',
  'food_type': '간편식류',
  'min_price': 7000,
  'max_price': 11000,
  'spice': 1,
  'base_people': 1},
 {'name': '핫도그',
  'category': '패스트푸드',
  'food_type': '간편식류',
  'min_price': 5500,
  'max_price': 9000,
  'spice': 1,
  'base_people': 1},
 {'name': '아라비아따 파스타',
  'category': '양식',
  'food_type': '면류',
  'min_price': 12500,
  'max_price': 16500,
  'spice': 3,
  'base_people': 1},
 {'name': '참치김밥',
  'category': '분식',
  'food_type': '밥류',
  'min_price': 4500,
  'max_price': 6500,
  'spice': 1,
  'base_people': 1},
 {'name': '치즈김밥',
  'category': '분식',
  'food_type': '밥류',
  'min_price': 4500,
  'max_price': 6500,
  'spice': 1,
  'base_people': 1},
 {'name': '컵밥',
  'category': '분식',
  'food_type': '밥류',
  'min_price': 5500,
  'max_price': 9000,
  'spice': 1,
  'base_people': 1},
 {'name': '쫄면',
  'category': '분식',
  'food_type': '면류',
  'min_price': 9000,
  'max_price': 11000,
  'spice': 3,
  'base_people': 1},
 {'name': '라볶이',
  'category': '분식',
  'food_type': '면류',
  'min_price': 8000,
  'max_price': 11000,
  'spice': 3,
  'base_people': 1},
 {'name': '어묵탕',
  'category': '분식',
  'food_type': '국물류',
  'min_price': 8000,
  'max_price': 11000,
  'spice': 1,
  'base_people': 1},
 {'name': '닭꼬치',
  'category': '분식',
  'food_type': '고기류',
  'min_price': 4500,
  'max_price': 8000,
  'spice': 2,
  'base_people': 1},
 {'name': '떡꼬치',
  'category': '분식',
  'food_type': '간편식류',
  'min_price': 3500,
  'max_price': 5500,
  'spice': 2,
  'base_people': 1},
 {'name': '야채튀김',
  'category': '분식',
  'food_type': '간편식류',
  'min_price': 4500,
  'max_price': 8000,
  'spice': 1,
  'base_people': 1},
 {'name': '불닭볶음면',
  'category': '분식',
  'food_type': '면류',
  'min_price': 5500,
  'max_price': 9000,
  'spice': 5,
  'base_people': 1},
 {'name': '양념치킨 한 마리',
  'category': '패스트푸드',
  'food_type': '고기류',
  'min_price': 22000,
  'max_price': 28000,
  'spice': 2,
  'base_people': 2},
 {'name': '간장치킨 한 마리',
  'category': '패스트푸드',
  'food_type': '고기류',
  'min_price': 22000,
  'max_price': 28000,
  'spice': 1,
  'base_people': 2},
 {'name': '마늘치킨 한 마리',
  'category': '패스트푸드',
  'food_type': '고기류',
  'min_price': 22000,
  'max_price': 28500,
  'spice': 1,
  'base_people': 2},
 {'name': '매운 양념치킨 한 마리',
  'category': '패스트푸드',
  'food_type': '고기류',
  'min_price': 23000,
  'max_price': 29500,
  'spice': 5,
  'base_people': 2},
 {'name': '순살 후라이드치킨',
  'category': '패스트푸드',
  'food_type': '고기류',
  'min_price': 20000,
  'max_price': 26000,
  'spice': 1,
  'base_people': 2},
 {'name': '순살 양념치킨',
  'category': '패스트푸드',
  'food_type': '고기류',
  'min_price': 21000,
  'max_price': 27000,
  'spice': 2,
  'base_people': 2},
 {'name': '치킨텐더',
  'category': '패스트푸드',
  'food_type': '고기류',
  'min_price': 10000,
  'max_price': 14500,
  'spice': 1,
  'base_people': 1},
 {'name': '닭날개구이',
  'category': '패스트푸드',
  'food_type': '고기류',
  'min_price': 13500,
  'max_price': 18000,
  'spice': 1,
  'base_people': 1},
 {'name': '파닭 한 마리',
  'category': '패스트푸드',
  'food_type': '고기류',
  'min_price': 22000,
  'max_price': 26500,
  'spice': 1,
  'base_people': 2},
 {'name': '치킨마요덮밥',
  'category': '패스트푸드',
  'food_type': '밥류',
  'min_price': 9000,
  'max_price': 12000,
  'spice': 1,
  'base_people': 1},
 {'name': '치킨버거 세트',
  'category': '패스트푸드',
  'food_type': '간편식류',
  'min_price': 9000,
  'max_price': 12500,
  'spice': 1,
  'base_people': 1},
 {'name': '치즈버거 세트',
  'category': '패스트푸드',
  'food_type': '간편식류',
  'min_price': 8000,
  'max_price': 11000,
  'spice': 1,
  'base_people': 1},
 {'name': '불고기버거 세트',
  'category': '패스트푸드',
  'food_type': '간편식류',
  'min_price': 8500,
  'max_price': 12000,
  'spice': 1,
  'base_people': 1},
 {'name': '새우버거 세트',
  'category': '패스트푸드',
  'food_type': '간편식류',
  'min_price': 8500,
  'max_price': 12000,
  'spice': 1,
  'base_people': 1},
 {'name': '더블치즈버거 세트',
  'category': '패스트푸드',
  'food_type': '간편식류',
  'min_price': 10000,
  'max_price': 14000,
  'spice': 1,
  'base_people': 1},
 {'name': '치킨버거 단품',
  'category': '패스트푸드',
  'food_type': '간편식류',
  'min_price': 5500,
  'max_price': 8000,
  'spice': 1,
  'base_people': 1},
 {'name': '감자튀김',
  'category': '패스트푸드',
  'food_type': '간편식류',
  'min_price': 3500,
  'max_price': 5500,
  'spice': 1,
  'base_people': 1},
 {'name': '치즈스틱',
  'category': '패스트푸드',
  'food_type': '간편식류',
  'min_price': 4500,
  'max_price': 6500,
  'spice': 1,
  'base_people': 1},
 {'name': '치킨너겟',
  'category': '패스트푸드',
  'food_type': '고기류',
  'min_price': 7000,
  'max_price': 10000,
  'spice': 1,
  'base_people': 1},
 {'name': '치킨팝콘',
  'category': '패스트푸드',
  'food_type': '고기류',
  'min_price': 8000,
  'max_price': 11000,
  'spice': 1,
  'base_people': 1},
 {'name': '어니언링',
  'category': '패스트푸드',
  'food_type': '간편식류',
  'min_price': 4000,
  'max_price': 6000,
  'spice': 1,
  'base_people': 1},
 {'name': '치킨랩',
  'category': '패스트푸드',
  'food_type': '간편식류',
  'min_price': 8500,
  'max_price': 12000,
  'spice': 1,
  'base_people': 1}]


CATEGORIES = ["한식", "중식", "일식", "양식", "분식", "패스트푸드", "상관없음"]

FOOD_TYPES = ["밥류", "면류", "국물류", "고기류", "간편식류", "상관없음"]

SPICE_METHODS = ["특정 단계만", "선택 단계 이하", "상관없음"]
SPICE_DESCRIPTIONS = {
    1: "맵지 않음",
    2: "약간 매움",
    3: "보통 매움",
    4: "많이 매움",
    5: "매우 매움",
}


def calculate_order_count(number_of_people, base_people):
    """식사 인원과 메뉴 기준 인원으로 필요한 주문 수량을 계산합니다."""
    return math.ceil(number_of_people / base_people)


def calculate_total_price(menu, order_count):
    """주문 수량을 반영해 예상 최저·최고 가격을 계산합니다."""
    return (
        menu["min_price"] * order_count,
        menu["max_price"] * order_count,
    )


def matches_category(menu, selected_category):
    """음식 종류 조건을 검사합니다."""
    return selected_category == "상관없음" or menu["category"] == selected_category


def matches_food_type(menu, selected_food_type):
    """음식 유형 조건을 검사합니다."""
    return selected_food_type == "상관없음" or menu["food_type"] == selected_food_type


def matches_spice(menu, spice_method, selected_spice):
    """매운맛 조건을 검사합니다."""
    if spice_method == "상관없음":
        return True
    menu_spice = menu["spice"]
    if menu_spice is None:
        return False
    if spice_method == "특정 단계만":
        return menu_spice == selected_spice
    if spice_method == "선택 단계 이하":
        return menu_spice <= selected_spice
    return False


def find_recommended_menus(criteria):
    """모든 조건을 만족하는 메뉴를 검색합니다."""
    results = []
    for menu in MENUS:
        order_count = calculate_order_count(criteria["number_of_people"], menu["base_people"])
        min_price, max_price = calculate_total_price(menu, order_count)
        if max_price > criteria["budget"]:
            continue
        if not matches_category(menu, criteria["selected_category"]):
            continue
        if not matches_food_type(menu, criteria["selected_food_type"]):
            continue
        if not matches_spice(menu, criteria["spice_method"], criteria["selected_spice"]):
            continue
        results.append({
            "name": menu["name"],
            "category": menu["category"],
            "food_type": menu["food_type"],
            "spice": menu["spice"],
            "order_count": order_count,
            "min_price": min_price,
            "max_price": max_price,
        })
    return results


def get_menu_changes(menu, criteria):
    """특정 메뉴를 추천하기 위해 바꿔야 하는 조건을 계산합니다."""
    changes = []
    order_count = calculate_order_count(criteria["number_of_people"], menu["base_people"])
    min_price, max_price = calculate_total_price(menu, order_count)

    if max_price > criteria["budget"]:
        changes.append({
            "field": "budget",
            "new": max_price,
            "description": f"예산을 {criteria['budget']:,}원에서 {max_price:,}원으로 변경",
            "budget_gap": max_price - criteria["budget"],
        })

    if criteria["selected_category"] != "상관없음" and menu["category"] != criteria["selected_category"]:
        new_category = menu["category"] if menu["category"] is not None else "상관없음"
        changes.append({
            "field": "selected_category",
            "new": new_category,
            "description": f"음식 종류를 '{criteria['selected_category']}'에서 '{new_category}'으로 변경",
            "budget_gap": 0,
        })

    if criteria["selected_food_type"] != "상관없음" and menu["food_type"] != criteria["selected_food_type"]:
        new_food_type = menu["food_type"] if menu["food_type"] is not None else "상관없음"
        changes.append({
            "field": "selected_food_type",
            "new": new_food_type,
            "description": f"음식 유형을 '{criteria['selected_food_type']}'에서 '{new_food_type}'으로 변경",
            "budget_gap": 0,
        })

    if criteria["spice_method"] != "상관없음":
        menu_spice = menu["spice"]
        if menu_spice is None:
            changes.append({
                "field": "spice_method",
                "new": "상관없음",
                "description": "매운맛 조건을 '상관없음'으로 변경",
                "budget_gap": 0,
            })
        elif criteria["spice_method"] == "특정 단계만" and menu_spice != criteria["selected_spice"]:
            changes.append({
                "field": "selected_spice",
                "new": menu_spice,
                "description": f"매운맛 단계를 {criteria['selected_spice']}단계만에서 {menu_spice}단계만으로 변경",
                "budget_gap": 0,
            })
        elif criteria["spice_method"] == "선택 단계 이하" and menu_spice > criteria["selected_spice"]:
            changes.append({
                "field": "selected_spice",
                "new": menu_spice,
                "description": f"매운맛 조건을 {criteria['selected_spice']}단계 이하에서 {menu_spice}단계 이하로 변경",
                "budget_gap": 0,
            })

    # 한 메뉴의 조건이 여러 개 맞지 않으면 조건을 한 가지씩 제안합니다.
    priority = {"selected_category": 1, "selected_food_type": 2,
                "selected_spice": 3, "spice_method": 3, "budget": 4}
    changes.sort(key=lambda item: priority.get(item["field"], 5))
    return changes, order_count, min_price, max_price


def find_nearby_menu_suggestions(criteria, rejected_names=None, preferred_name=None):
    """바꿔야 할 조건 수가 적은 메뉴를 우선으로 근접 후보를 찾습니다."""
    rejected_names = rejected_names or set()
    suggestions = []
    for menu_index, menu in enumerate(MENUS):
        if menu["name"] in rejected_names:
            continue
        changes, order_count, min_price, max_price = get_menu_changes(menu, criteria)
        if not changes:
            continue
        suggestions.append({
            "menu": menu,
            "changes": changes,
            "change_count": len(changes),
            "order_count": order_count,
            "min_price": min_price,
            "max_price": max_price,
            "budget_gap": max(0, max_price - criteria["budget"]),
            "menu_index": menu_index,
        })
    suggestions.sort(key=lambda item: (
        0 if item["menu"]["name"] == preferred_name else 1,
        item["change_count"],
        item["budget_gap"],
        item["menu_index"],
    ))
    return suggestions


def apply_change(criteria, change):
    """사용자가 수락한 근접 메뉴 조건 변경을 반영합니다."""
    updated = criteria.copy()
    updated[change["field"]] = change["new"]
    if change["field"] == "spice_method" and change["new"] == "상관없음":
        updated["selected_spice"] = None
    return updated


def choose_menu(results, previous_name=None, preferred_name=None):
    """추천 결과 중 메뉴 하나를 선택합니다."""
    if preferred_name:
        for item in results:
            if item["name"] == preferred_name:
                return item
    choices = results
    if previous_name and len(results) > 1:
        other_choices = [item for item in results if item["name"] != previous_name]
        if other_choices:
            choices = other_choices
    return random.choice(choices)


def render_result_card(menu, total_count):
    """추천 메뉴를 카드 형태로 보여 줍니다."""
    st.success("조건에 맞는 메뉴를 찾았습니다!")
    with st.container(border=True):
        st.subheader(f"🍽️ {menu['name']}")
        col1, col2, col3 = st.columns(3)
        col1.metric("주문 수량", f"{menu['order_count']}개")
        col2.metric("최저 예상 가격", f"{menu['min_price']:,}원")
        col3.metric("최고 예상 가격", f"{menu['max_price']:,}원")
        st.caption(f"조건에 맞는 메뉴 {total_count}개 중 추천")
        st.caption("가격은 2026년 9월 참가격 외식비와 2025년 외식업체 조사 가격을 참고해 설정한 예시 범위입니다. 업체·지역·배달 주문에 따라 달라지며 배달비는 제외했습니다.")


# -------------------- 웹앱 화면 --------------------

st.markdown(
    "<div style='color:#647A62;font-size:0.78rem;font-weight:700;letter-spacing:0.12em;margin-bottom:0.35rem;'>TODAY'S MENU GUIDE</div>",
    unsafe_allow_html=True,
)
st.title("🍽️ 오늘 뭐 먹지?")
st.markdown("### 사용자 맞춤형 배달 메뉴 추천")
st.write("예산과 취향을 선택하면 조건에 맞는 메뉴를 추천해 드립니다.")
st.caption(f"현재 {len(MENUS)}개 메뉴 등록 · 한식, 중식, 일식, 양식, 분식, 패스트푸드")
st.info("여러 조건을 한 번에 바꾸려면 바꾸고 싶은 항목을 각각 수정한 뒤 다시 추천 버튼을 누르세요. 수정하지 않은 조건은 그대로 유지됩니다.")

with st.expander("가격 기준 및 참고 자료"):
    st.write("가격 범위는 최근 외식 가격 조사와 메뉴별 대표 가격을 참고해 프로그램용으로 설정했습니다. 실제 음식점, 지역, 배달앱, 메뉴 구성에 따라 달라질 수 있으며 배달비는 제외했습니다.")
    st.markdown("- [한국소비자원 참가격 외식비](https://www.price.go.kr/tprice/portal/servicepriceinfo/dineoutprice/dineOutPriceList.do) — 2026년 9월 기준 지역별 외식 메뉴 평균")
    st.markdown("- [농림축산식품부 2025 외식업체 경영실태 조사 통계보고서](https://www.mafra.go.kr/bbs/home/798/595247/download.do) — 업종·메뉴별 대표 가격 조사")

with st.expander("등록된 메뉴의 음식 종류·음식 유형 확인"):
    st.caption("음식 종류는 음식의 계열, 음식 유형은 메뉴의 주된 형태를 기준으로 분류했습니다.")
    st.caption("쌀국수와 회덮밥은 기존 기획대로 특정 음식 종류에 넣지 않아 '상관없음'을 선택했을 때만 추천됩니다.")
    st.caption("떡볶이는 기존 기획대로 특정 음식 유형에 넣지 않았습니다. 라볶이는 라면이 포함된 메뉴이므로 면류로 분류했습니다.")
    classification_rows = [
        {
            "메뉴": menu["name"],
            "음식 종류": menu["category"] or "상관없음 선택 시",
            "음식 유형": menu["food_type"] or "상관없음 선택 시",
        }
        for menu in MENUS
    ]
    st.dataframe(classification_rows, use_container_width=True, hide_index=True, height=460)

with st.expander("메뉴별 매운맛 단계 확인 (전체 115개)"):
    st.caption("기본·대표 조리법을 기준으로 분류한 예시입니다. 음식점의 양념, 조리법, 맵기 선택 옵션에 따라 실제 매운맛은 달라질 수 있습니다.")
    spice_rows = [
        {
            "메뉴": menu["name"],
            "음식 종류": menu["category"] or "상관없음 선택 시",
            "매운맛": f'{menu["spice"]}단계 ({SPICE_DESCRIPTIONS[menu["spice"]]})',
        }
        for menu in MENUS
    ]
    st.dataframe(spice_rows, use_container_width=True, hide_index=True)

DEFAULT_CRITERIA = {
    "budget": 40000,
    "number_of_people": 2,
    "selected_category": "상관없음",
    "selected_food_type": "상관없음",
    "spice_method": "상관없음",
    "selected_spice": 1,
}

if "criteria" not in st.session_state:
    st.session_state.criteria = DEFAULT_CRITERIA.copy()
if "search_started" not in st.session_state:
    st.session_state.search_started = False
if "last_result_name" not in st.session_state:
    st.session_state.last_result_name = None
if "preferred_nearby_name" not in st.session_state:
    st.session_state.preferred_nearby_name = None
if "rejected_nearby_names" not in st.session_state:
    st.session_state.rejected_nearby_names = set()

criteria = st.session_state.criteria
# 기존 앱에서 선택했던 "치킨" 분류가 남아 있으면 새 분류인 "패스트푸드"로 옮깁니다.
if criteria.get("selected_category") == "치킨":
    criteria["selected_category"] = "패스트푸드"

# 일반 Streamlit 위젯을 사용해 선택값이 바뀌는 즉시 화면이 갱신되도록 합니다.
# 따라서 매운맛 조건을 '특정 단계만' 또는 '선택 단계 이하'로 바꾸면
# 메뉴 찾기 버튼을 누르기 전에도 매운맛 단계 선택 슬라이더가 바로 나타납니다.
st.subheader("추천 조건 설정")
left, right = st.columns(2)
with left:
    budget_input = st.number_input(
        "최대 예산 (원)", min_value=1000, max_value=500000,
        step=1000, value=int(criteria["budget"]),
    )
    people_input = st.number_input(
        "식사 인원", min_value=1, max_value=30,
        step=1, value=int(criteria["number_of_people"]),
    )
    category_input = st.selectbox(
        "음식 종류", CATEGORIES,
        index=CATEGORIES.index(criteria["selected_category"]),
    )
with right:
    food_type_input = st.selectbox(
        "음식 유형", FOOD_TYPES,
        index=FOOD_TYPES.index(criteria["selected_food_type"]),
    )
    spice_method_input = st.selectbox(
        "매운맛 조건", SPICE_METHODS,
        index=SPICE_METHODS.index(criteria["spice_method"]),
    )
    st.caption("1단계: 맵지 않음 · 2단계: 약간 매움 · 3단계: 보통 매움 · 4단계: 많이 매움 · 5단계: 매우 매움")
    st.caption("메뉴별 단계는 기본 조리법 기준이며, 가게나 양념 선택에 따라 실제 매운맛은 달라질 수 있습니다.")
    if spice_method_input == "상관없음":
        spice_input = None
        st.caption("매운맛 단계는 추천 조건에 반영하지 않습니다.")
    else:
        current_spice = criteria["selected_spice"] or 1
        spice_input = st.select_slider(
            "원하는 매운맛 단계",
            options=[1, 2, 3, 4, 5],
            value=int(current_spice),
            format_func=lambda value: f"{value}단계 ({SPICE_DESCRIPTIONS[value]})",
        )

submitted = st.button("🔎 이 조건으로 메뉴 찾기", use_container_width=True)

if submitted:
    st.session_state.criteria = {
        "budget": int(budget_input),
        "number_of_people": int(people_input),
        "selected_category": category_input,
        "selected_food_type": food_type_input,
        "spice_method": spice_method_input,
        "selected_spice": spice_input,
    }
    st.session_state.search_started = True
    st.session_state.last_result_name = None
    st.session_state.preferred_nearby_name = None
    st.session_state.rejected_nearby_names = set()
    st.rerun()

if st.session_state.search_started:
    criteria = st.session_state.criteria
    st.divider()
    st.subheader("추천 결과")

    with st.expander("현재 적용 중인 조건 보기", expanded=False):
        st.write(f"예산: {criteria['budget']:,}원")
        st.write(f"식사 인원: {criteria['number_of_people']}명")
        st.write(f"음식 종류: {criteria['selected_category']}")
        st.write(f"음식 유형: {criteria['selected_food_type']}")
        if criteria["spice_method"] == "상관없음":
            st.write("매운맛: 상관없음")
        else:
            st.write(f"매운맛: {criteria['spice_method']} / {criteria['selected_spice']}단계")

    results = find_recommended_menus(criteria)

    if results:
        # 결과가 이미 있으면 같은 페이지가 다시 그려져도 메뉴가 바뀌지 않게 유지합니다.
        result_names = {item["name"] for item in results}
        if st.session_state.last_result_name not in result_names:
            chosen = choose_menu(
                results,
                previous_name=None,
                preferred_name=st.session_state.preferred_nearby_name,
            )
            st.session_state.last_result_name = chosen["name"]
            st.session_state.preferred_nearby_name = None

        current_result = next(
            item for item in results if item["name"] == st.session_state.last_result_name
        )
        render_result_card(current_result, len(results))

        if st.button("🎲 같은 조건으로 다른 메뉴 추천", use_container_width=True):
            new_result = choose_menu(results, previous_name=current_result["name"])
            st.session_state.last_result_name = new_result["name"]
            st.rerun()

    else:
        st.warning("현재 입력한 모든 조건에 맞는 메뉴가 없습니다.")
        suggestions = find_nearby_menu_suggestions(
            criteria,
            rejected_names=st.session_state.rejected_nearby_names,
            preferred_name=st.session_state.preferred_nearby_name,
        )

        if suggestions:
            suggestion = suggestions[0]
            menu = suggestion["menu"]
            next_change = suggestion["changes"][0]
            st.subheader("가장 가까운 메뉴를 찾았습니다")
            with st.container(border=True):
                st.markdown(f"### 🍴 {menu['name']}")
                st.write(f"필요 주문 수량: {suggestion['order_count']}개")
                st.write(f"예상 가격: {suggestion['min_price']:,}원~{suggestion['max_price']:,}원")
                if suggestion["change_count"] == 1:
                    st.write("조건 하나만 바꾸면 이 메뉴를 추천할 수 있습니다.")
                else:
                    st.write(f"이 메뉴를 추천하려면 총 {suggestion['change_count']}개 조건을 바꿔야 합니다. 한 가지씩 확인하겠습니다.")
                st.info(f"**이 조건으로 바꾸시겠습니까?**\n\n{next_change['description']}")
                yes_col, no_col = st.columns(2)
                with yes_col:
                    if st.button(
                        "예, 조건 변경",
                        type="primary",
                        use_container_width=True,
                        key="nearby_accept_button_light",
                    ):
                        st.session_state.criteria = apply_change(criteria, next_change)
                        st.session_state.preferred_nearby_name = menu["name"]
                        st.session_state.last_result_name = None
                        st.rerun()
                with no_col:
                    if st.button("아니요, 다음 메뉴", use_container_width=True):
                        st.session_state.rejected_nearby_names.add(menu["name"])
                        st.session_state.preferred_nearby_name = None
                        st.rerun()
        else:
            st.info("더 이상 제안할 수 있는 근접 메뉴가 없습니다. 위 조건을 직접 수정해 다시 검색해 주세요.")

st.divider()
st.caption("※ 메뉴 가격은 2026년 9월 참가격 외식비 및 2025년 외식업체 경영실태 조사 가격을 참고한 예시 범위입니다. 실제 음식점·지역·배달 주문 가격과 다를 수 있으며 배달비는 포함하지 않습니다.")
