import streamlit as st

st.set_page_config(page_title="단위 변환기", page_icon="📏", layout="centered")

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(180deg, #f7fbff 0%, #eef9f1 100%);
    }
    .main-card {
        background: rgba(255, 255, 255, 0.88);
        border: 2px solid #d7ecff;
        border-radius: 24px;
        padding: 2rem 2rem 1.5rem 2rem;
        box-shadow: 0 10px 30px rgba(101, 154, 190, 0.14);
    }
    .title-box {
        text-align: center;
        margin-bottom: 1.25rem;
    }
    .title-box h1 {
        color: #2a6f97;
        font-size: 2.2rem;
        margin-bottom: 0.25rem;
    }
    .title-box p {
        color: #4f6d7a;
        font-size: 1rem;
        margin-top: 0;
    }
    .result-box {
        background: #fff9d9;
        border: 2px dashed #f2c94c;
        border-radius: 18px;
        padding: 1rem 1.2rem;
        text-align: center;
        margin-top: 1rem;
    }
    .result-value {
        color: #d97706;
        font-size: 2rem;
        font-weight: 700;
        margin: 0;
    }
    .result-label {
        color: #7c5c00;
        margin-top: 0.25rem;
        font-size: 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="main-card">
        <div class="title-box">
            <h1>📏 알기 쉬운 단위 변환기</h1>
            <p>숫자를 입력하고 단위를 고르면 바로 결과가 보여요.</p>
        </div>
    """,
    unsafe_allow_html=True,
)

value = st.number_input("숫자를 입력해 주세요", min_value=0.0, value=1.0, step=1.0)
conversion = st.selectbox(
    "변환할 단위를 선택해 주세요",
    ["cm to mm", "kg to g", "m to cm"],
)

conversion_map = {
    "cm to mm": ("mm", 10),
    "kg to g": ("g", 1000),
    "m to cm": ("cm", 100),
}

unit, multiplier = conversion_map[conversion]
result = value * multiplier

st.markdown(
    f"""
    <div class="result-box">
        <p class="result-value">{result:g} {unit}</p>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.expander("단위 변환 공식"):
    if conversion == "cm to mm":
        st.write(f"{value:g} cm × 10 = {result:g} mm")
    elif conversion == "kg to g":
        st.write(f"{value:g} kg × 1000 = {result:g} g")
    else:
        st.write(f"{value:g} m × 100 = {result:g} cm")

st.markdown("</div>", unsafe_allow_html=True)
