from urllib.parse import quote

import streamlit as st

st.set_page_config(page_title="마트 탈출 수학 게임", page_icon="🛒", layout="wide")

if "solved_corners" not in st.session_state:
	st.session_state.solved_corners = {"fruit": False, "snack": False, "stationery": False}

if "active_corner" not in st.session_state:
	st.session_state.active_corner = "fruit"

if "feedback" not in st.session_state:
	st.session_state.feedback = ""


def normalize_answer(value: str) -> str:
	return value.replace(" ", "").replace(",", "").lower()


store_background_svg = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900">
  <defs>
	<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1">
	  <stop offset="0%" stop-color="#fffdf6"/>
	  <stop offset="100%" stop-color="#eef7ff"/>
	st.balloons()
	<linearGradient id="shelf" x1="0" y1="0" x2="0" y2="1">
	  <stop offset="0%" stop-color="#ffffff"/>
	  <stop offset="100%" stop-color="#dff1ff"/>
	</linearGradient>
  </defs>
  <rect width="1600" height="900" fill="url(#sky)"/>
	<rect y="640" width="1600" height="260" fill="url(#floor)"/>
	<rect x="90" y="120" width="1420" height="470" rx="34" fill="#fffdf8" stroke="#ffd37d" stroke-width="10"/>
	<rect x="155" y="180" width="360" height="320" rx="22" fill="url(#shelf)" stroke="#8ecae6" stroke-width="8"/>
	<rect x="620" y="180" width="360" height="320" rx="22" fill="url(#shelf)" stroke="#f6a7b6" stroke-width="8"/>
	<rect x="1085" y="180" width="360" height="320" rx="22" fill="url(#shelf)" stroke="#90be6d" stroke-width="8"/>
	<rect x="180" y="235" width="300" height="26" rx="13" fill="#4d96ff"/>
	<rect x="180" y="315" width="300" height="26" rx="13" fill="#4d96ff"/>
	<rect x="180" y="395" width="300" height="26" rx="13" fill="#4d96ff"/>
	<rect x="645" y="235" width="300" height="26" rx="13" fill="#ff7aa2"/>
	<rect x="645" y="315" width="300" height="26" rx="13" fill="#ff7aa2"/>
	<rect x="645" y="395" width="300" height="26" rx="13" fill="#ff7aa2"/>
	<rect x="1110" y="235" width="300" height="26" rx="13" fill="#6bbf59"/>
	<rect x="1110" y="315" width="300" height="26" rx="13" fill="#6bbf59"/>
	<rect x="1110" y="395" width="300" height="26" rx="13" fill="#6bbf59"/>
	<g fill="#ffd166">
	  <circle cx="235" cy="205" r="26"/>
	  <circle cx="300" cy="205" r="26"/>
	  <circle cx="365" cy="205" r="26"/>
	</g>
	<g fill="#ff6b6b">
	  <circle cx="700" cy="205" r="18"/>
	  <circle cx="760" cy="205" r="18"/>
	  <circle cx="820" cy="205" r="18"/>
	</g>
	<g fill="#74c69d">
	  <rect x="1125" y="205" width="46" height="56" rx="8"/>
	  <rect x="1190" y="205" width="46" height="56" rx="8"/>
	  <rect x="1255" y="205" width="46" height="56" rx="8"/>
	</g>
	<rect x="110" y="600" width="1380" height="34" rx="17" fill="#e28f2d"/>
	<rect x="150" y="642" width="1300" height="16" rx="8" fill="#c77d21"/>
	<rect x="1260" y="470" width="220" height="170" rx="20" fill="#ffffff" stroke="#ffb703" stroke-width="8"/>
	<rect x="1280" y="500" width="180" height="22" rx="11" fill="#ffd166"/>
	<rect x="1280" y="540" width="180" height="22" rx="11" fill="#ffd166"/>
	<rect x="1280" y="580" width="180" height="22" rx="11" fill="#ffd166"/>
	<rect x="1040" y="470" width="180" height="90" rx="18" fill="#fff1f1" stroke="#e76f51" stroke-width="8"/>
	<rect x="1060" y="490" width="140" height="20" rx="10" fill="#e76f51"/>
	<rect x="1080" y="520" width="100" height="18" rx="9" fill="#f4a261"/>
	<rect x="1060" y="570" width="140" height="20" rx="10" fill="#e76f51"/>
  </g>
  <text x="135" y="95" text-anchor="start" font-size="42" font-family="Arial, sans-serif" fill="#7a4e00" font-weight="800">마트 입구</text>
  <text x="240" y="610" text-anchor="middle" font-size="38" font-family="Arial, sans-serif" fill="#2364aa" font-weight="700">과일 코너</text>
  <text x="800" y="610" text-anchor="middle" font-size="38" font-family="Arial, sans-serif" fill="#d1495b" font-weight="700">과자 코너</text>
  <text x="1260" y="610" text-anchor="middle" font-size="38" font-family="Arial, sans-serif" fill="#2d6a4f" font-weight="700">문구 코너</text>
  <text x="800" y="88" text-anchor="middle" font-size="58" font-family="Arial, sans-serif" fill="#7a4e00" font-weight="800">마트 탈출 수학 게임</text>
</svg>
"""

encoded_background = quote(store_background_svg)

store_background_css = """
<style>
.stApp {{
	background-image: linear-gradient(rgba(255, 252, 240, 0.36), rgba(255, 252, 240, 0.42)), url("data:image/svg+xml;utf8,__SVG__");
	background-size: cover;
	background-position: center;
	background-attachment: fixed;
}}
.overlay-wrap {{
	background: rgba(255, 255, 255, 0.55);
	border: 3px solid rgba(255, 220, 140, 0.8);
	border-radius: 26px;
	padding: 1.5rem;
	box-shadow: 0 14px 40px rgba(140, 100, 30, 0.16);
}}
.hero-title {{
	text-align: center;
	margin-bottom: 1rem;
}}
.hero-title h1 {{
	margin: 0;
	color: #a85d00;
	font-size: 2.4rem;
	text-shadow: 0 2px 0 rgba(255,255,255,0.8);
}}
.hero-title p {{
	margin: 0.35rem 0 0 0;
	color: #4f5d6b;
	font-size: 1rem;
}}
.corner-card {{
	background: rgba(255, 255, 255, 0.8);
	border-radius: 22px;
	padding: 1rem;
	border: 2px solid rgba(255, 214, 102, 0.85);
}}
.corner-btn button {{
	width: 100%;
	height: 72px;
	font-size: 1.2rem !important;
	font-weight: 800;
	border-radius: 18px !important;
	border: 0 !important;
	background: linear-gradient(180deg, #ffe66d 0%, #ffbe0b 100%) !important;
	color: #5b3a00 !important;
	box-shadow: 0 8px 0 #e09d00 !important;
}
.corner-btn button:hover {{
	transform: translateY(-2px);
}}
.badge {{
	display: inline-block;
	padding: 0.25rem 0.7rem;
	border-radius: 999px;
	font-size: 0.9rem;
	font-weight: 700;
	margin-bottom: 0.5rem;
}}
.fruit {{ background: #ffe7ee; color: #c9184a; }}
.snack {{ background: #fff3bf; color: #9a6700; }}
.stationery {{ background: #e7f5ff; color: #1864ab; }}
.question-box {{
	background: rgba(255,255,255,0.95);
	border-radius: 22px;
	padding: 1.2rem;
	border: 2px solid rgba(255, 214, 102, 0.8);
	margin-top: 1rem;
}}
.feedback-ok {{
	background: #e9fff3;
	border-left: 6px solid #2f9e44;
	padding: 0.85rem 1rem;
	border-radius: 14px;
	color: #236b31;
	font-weight: 700;
	margin-top: 0.8rem;
}}
.feedback-no {{
	background: #fff1f1;
	border-left: 6px solid #e03131;
	padding: 0.85rem 1rem;
	border-radius: 14px;
	color: #a61e1e;
	font-weight: 700;
	margin-top: 0.8rem;
}}
.victory {{
	position: fixed;
	inset: 0;
	z-index: 9999;
	display: flex;
	align-items: center;
	justify-content: center;
	background: radial-gradient(circle at center, rgba(255,255,255,0.2), rgba(255,255,255,0.7));
	pointer-events: none;
}}
.victory-box {{
	text-align: center;
	background: rgba(255, 255, 255, 0.92);
	border: 5px solid #ffd166;
	border-radius: 32px;
	padding: 2rem 2.25rem;
	box-shadow: 0 20px 70px rgba(0,0,0,0.18);
}}
.victory-box h2 {{
	margin: 0;
	color: #d97706;
	font-size: 2.4rem;
}}
.victory-box p {{
	margin: 0.7rem 0 0 0;
	color: #30506b;
	font-size: 1.2rem;
	font-weight: 700;
}}
@keyframes burst {{
	0% {{ transform: scale(0.2); opacity: 0; }}
	20% {{ opacity: 1; }}
	100% {{ transform: scale(1.15); opacity: 0; }}
}}
.firework {{
	position: absolute;
	width: 18px;
	height: 18px;
	border-radius: 50%;
	box-shadow:
		0 -70px #ff595e,
		50px -50px #ffca3a,
		70px 0 #8ac926,
		50px 50px #1982c4,
		0 70px #6a4c93,
		-50px 50px #ff924c,
		-70px 0 #ff595e,
		-50px -50px #ffca3a;
	animation: burst 1.1s ease-out infinite;
}
.firework.one {{ top: 18%; left: 18%; animation-delay: 0s; }}
.firework.two {{ top: 20%; right: 18%; animation-delay: 0.2s; }}
.firework.three {{ bottom: 18%; left: 24%; animation-delay: 0.4s; }}
.firework.four {{ bottom: 20%; right: 24%; animation-delay: 0.6s; }}
</style>
""".replace("__SVG__", encoded_background)

st.markdown(store_background_css, unsafe_allow_html=True)

quiz_data = {
	"fruit": {
		"label": "과일 코너",
		"badge": "fruit",
		"question": "213g 사과 3개의 무게는 얼마일까요?",
		"answer": "639g",
		"hint": "213을 3번 더하면 돼요.",
	},
	"snack": {
		"label": "과자 코너",
		"badge": "snack",
		"question": "과자 4봉지의 무게가 한 봉지당 250g이라면 모두 몇 kg일까요?",
		"answer": "1kg",
		"hint": "250g × 4 = 1000g, 1000g은 1kg예요.",
	},
	"stationery": {
		"label": "문구 코너",
		"badge": "stationery",
		"question": "문구 코너에서 자를 이어 붙였더니 길이가 300cm가 되었어요. 몇 m일까요?",
		"answer": "3m",
		"hint": "100cm는 1m예요. 300cm가 몇 m인지 생각해 보세요.",
	},
}

st.markdown(
	"""
	<div class="overlay-wrap">
		<div class="hero-title">
			<h1>🛒 마트 탈출 수학 게임</h1>
			<p>세 개의 코너를 모두 해결하면 마트 문이 열려요!</p>
		</div>
	""",
	unsafe_allow_html=True,
)

solved_count = sum(1 for solved in st.session_state.solved_corners.values() if solved)
st.markdown(f"<div class='question-box'><strong>진행 상황:</strong> {solved_count} / 3 개 해결</div>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
	st.markdown('<div class="corner-card">', unsafe_allow_html=True)
	st.markdown('<div class="badge fruit">과일 코너</div>', unsafe_allow_html=True)
	if st.button("과일 코너", key="fruit_btn"):
		st.session_state.active_corner = "fruit"
	st.markdown('</div>', unsafe_allow_html=True)

with col2:
	st.markdown('<div class="corner-card">', unsafe_allow_html=True)
	st.markdown('<div class="badge snack">과자 코너</div>', unsafe_allow_html=True)
	if st.button("과자 코너", key="snack_btn"):
		st.session_state.active_corner = "snack"
	st.markdown('</div>', unsafe_allow_html=True)

with col3:
	st.markdown('<div class="corner-card">', unsafe_allow_html=True)
	st.markdown('<div class="badge stationery">문구 코너</div>', unsafe_allow_html=True)
	if st.button("문구 코너", key="stationery_btn"):
		st.session_state.active_corner = "stationery"
	st.markdown('</div>', unsafe_allow_html=True)

corner = st.session_state.active_corner
quiz = quiz_data[corner]

st.markdown('<div class="question-box">', unsafe_allow_html=True)
st.markdown(f"<div class='badge {quiz['badge']}'>{quiz['label']} 퀴즈</div>", unsafe_allow_html=True)
st.subheader(quiz["question"])

with st.form(f"quiz_form_{corner}"):
	choice = st.text_input("정답을 직접 입력해주세요. 단위까지 정확하게도 함께 써 주세요.", key=f"input_{corner}")
	submitted = st.form_submit_button("제출")

	if submitted:
		if normalize_answer(choice) == normalize_answer(quiz["answer"]):
			st.session_state.solved_corners[corner] = True
			st.session_state.feedback = f"<div class='feedback-ok'>정답이에요! {quiz['hint']}</div>"
		else:
			st.session_state.feedback = f"<div class='feedback-no'>다시 시도해 보세요! 힌트: {quiz['hint']}</div>"

if st.session_state.feedback:
	st.markdown(st.session_state.feedback, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

solved_count = sum(1 for solved in st.session_state.solved_corners.values() if solved)
if solved_count == 3:
	st.markdown(
		"""
		<div class="victory">
			<div class="firework one"></div>
			<div class="firework two"></div>
			<div class="firework three"></div>
			<div class="firework four"></div>
			<div class="victory-box">
				<h2>마트 탈출 성공!</h2>
				<p>당신은 수학 천재!</p>
			</div>
		</div>
		""",
		unsafe_allow_html=True,
	)
	st.balloons()
