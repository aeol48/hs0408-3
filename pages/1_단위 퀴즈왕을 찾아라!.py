import streamlit as st

st.set_page_config(page_title="단위 퀴즈왕을 찾아라!", page_icon="🏆", layout="centered")

st.markdown(
	"""
	<style>
	.stApp {
		background: linear-gradient(180deg, #fff8e7 0%, #f2fbff 100%);
	}
	.quiz-card {
		background: rgba(255, 255, 255, 0.92);
		border: 2px solid #ffe1a8;
		border-radius: 24px;
		padding: 2rem;
		box-shadow: 0 12px 30px rgba(240, 173, 78, 0.12);
	}
	.quiz-title {
		text-align: center;
		margin-bottom: 1.5rem;
	}
	.quiz-title h1 {
		color: #d97706;
		font-size: 2.2rem;
		margin-bottom: 0.35rem;
	}
	.quiz-title p {
		color: #5f6b73;
		margin-top: 0;
		font-size: 1rem;
	}
	.score-box {
		background: #fff3bf;
		border-radius: 18px;
		padding: 0.9rem 1rem;
		text-align: center;
		margin: 1rem 0 1.25rem 0;
		font-size: 1.05rem;
		font-weight: 700;
		color: #8a5a00;
	}
	.feedback-correct {
		background: #e8fff2;
		border-left: 6px solid #2f9e44;
		padding: 0.8rem 1rem;
		border-radius: 14px;
		margin-top: 0.75rem;
		color: #236b31;
	}
	.feedback-wrong {
		background: #fff1f1;
		border-left: 6px solid #e03131;
		padding: 0.8rem 1rem;
		border-radius: 14px;
		margin-top: 0.75rem;
		color: #a61e1e;
	}
	.success-center {
		text-align: center;
		font-size: 1.2rem;
		font-weight: 700;
		color: #2f9e44;
		margin: 1rem 0 0.5rem 0;
	}
	</style>
	""",
	unsafe_allow_html=True,
)

if "quiz_score" not in st.session_state:
	st.session_state.quiz_score = 0

if "quiz_round" not in st.session_state:
	st.session_state.quiz_round = 0

if "quiz_reviewed" not in st.session_state:
	st.session_state.quiz_reviewed = False

question_sets = [
	[
		{
			"question": "1km는 몇 m일까요?",
			"options": ["100m", "1,000m", "10,000m"],
			"answer": "1,000m",
			"hint": "1km는 1000m와 같아요.",
		},
		{
			"question": "500g은 몇 kg일까요?",
			"options": ["0.5kg", "5kg", "50kg"],
			"answer": "0.5kg",
			"hint": "1000g이 1kg이므로, 500g은 절반이에요.",
		},
		{
			"question": "2m는 몇 cm일까요?",
			"options": ["20cm", "200cm", "2,000cm"],
			"answer": "200cm",
			"hint": "1m는 100cm예요.",
		},
	],
	[
		{
			"question": "3kg는 몇 g일까요?",
			"options": ["30g", "300g", "3,000g"],
			"answer": "3,000g",
			"hint": "1kg는 1000g이에요.",
		},
		{
			"question": "250cm는 몇 m일까요?",
			"options": ["2.5m", "25m", "0.25m"],
			"answer": "2.5m",
			"hint": "100cm가 1m이므로 250cm는 2.5m예요.",
		},
		{
			"question": "4m는 몇 cm일까요?",
			"options": ["40cm", "400cm", "4,000cm"],
			"answer": "400cm",
			"hint": "1m는 100cm예요.",
		},
	],
]

questions = question_sets[st.session_state.quiz_round % len(question_sets)]

st.markdown(
	"""
	<div class="quiz-card">
		<div class="quiz-title">
			<h1>🏆 단위 퀴즈왕을 찾아라!</h1>
			<p>초등학교 수준의 단위 변환 퀴즈를 풀어 보세요.</p>
		</div>
	""",
	unsafe_allow_html=True,
)

with st.form("unit_quiz_form"):
	answers = []
	for index, item in enumerate(questions, start=1):
		st.subheader(f"문제 {index}")
		choice = st.radio(
			item["question"],
			item["options"],
			index=0,
			key=f"question_{st.session_state.quiz_round}_{index}",
		)
		answers.append(choice)

	submitted = st.form_submit_button("제출")

if submitted:
	correct_count = 0
	for index, item in enumerate(questions):
		if answers[index] == item["answer"]:
			correct_count += 1
			st.markdown(
				f'<div class="feedback-correct">문제 {index + 1}: 정답이에요!</div>',
				unsafe_allow_html=True,
			)
		else:
			st.markdown(
				f'<div class="feedback-wrong">문제 {index + 1}: 다시 한번 생각해 보세요! 힌트: {item["hint"]}</div>',
				unsafe_allow_html=True,
			)

	st.session_state.quiz_score = correct_count
	st.session_state.quiz_reviewed = True
	if correct_count == len(questions):
		st.markdown(
			'<div class="success-center">단위 퀴즈왕이에요! 다음 페이지로 이동하세요!</div>',
			unsafe_allow_html=True,
		)
		st.balloons()

st.markdown(
	f'<div class="score-box">맞힌 개수: {st.session_state.quiz_score} / {len(questions)}</div>',
	unsafe_allow_html=True,
)

if st.session_state.quiz_reviewed:
	if st.button("다시하기"):
		st.session_state.quiz_round += 1
		st.session_state.quiz_score = 0
		st.session_state.quiz_reviewed = False
		st.rerun()

st.markdown("</div>", unsafe_allow_html=True)
