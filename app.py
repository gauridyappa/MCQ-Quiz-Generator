
import streamlit as st
from quiz_generator import generate_mcqs

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="MCQ Quiz Generator",
    page_icon="📝",
    layout="wide"
)

# --------------------------------------------------
# SESSION STATE INITIALIZATION
# --------------------------------------------------

if "quiz" not in st.session_state:
    st.session_state.quiz = None

if "submitted" not in st.session_state:
    st.session_state.submitted = False

if "answers" not in st.session_state:
    st.session_state.answers = {}

if "quiz_id" not in st.session_state:
    st.session_state.quiz_id = 0


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.main {
    background-color: #f8f9fc;
}

.title {
    text-align: center;
    color: #243b64;
    font-size: 38px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #64748b;
    font-size: 17px;
}

div.stButton > button {
    border-radius: 8px;
    font-weight: 600;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# APPLICATION HEADER
# --------------------------------------------------

st.markdown(
    '<div class="title">📝 MCQ Quiz Generator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Generate AI-powered quizzes from your study material'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------------------------
# QUIZ GENERATION SECTION
# --------------------------------------------------

st.header("📚 Create Your Quiz")

study_material = st.text_area(
    "Paste your chapter or study material",
    height=250,
    placeholder=(
        "Paste your notes, textbook chapter, "
        "or study material here..."
    )
)

col1, col2 = st.columns(2)

with col1:
    question_count = st.selectbox(
        "Number of Questions",
        [5, 10, 15, 20]
    )

with col2:
    difficulty = st.selectbox(
        "Difficulty Level",
        ["Easy", "Medium", "Hard"]
    )


# --------------------------------------------------
# GENERATE QUIZ BUTTON
# --------------------------------------------------

if st.button("✨ Generate Quiz", use_container_width=True):

    if not study_material.strip():

        st.warning(
            "Please enter some study material first."
        )

    else:

        with st.spinner(
            "Generating your quiz using Gemini AI..."
        ):

            try:

                quiz = generate_mcqs(
                    study_material=study_material,
                    number_of_questions=question_count,
                    difficulty=difficulty
                )

                st.session_state.quiz = quiz
                st.session_state.submitted = False
                st.session_state.answers = {}

                # New quiz gets fresh answer widget keys
                st.session_state.quiz_id += 1

                st.success(
                    "Your quiz has been generated successfully!"
                )

            except Exception as error:

                st.error(str(error))


# --------------------------------------------------
# DISPLAY GENERATED QUIZ
# --------------------------------------------------

if st.session_state.quiz:

    st.divider()

    st.header("🧠 Attempt Your Quiz")

    questions = st.session_state.quiz["questions"]

    st.write(
        f"**Total Questions:** {len(questions)}"
    )

    # --------------------------------------------------
    # QUIZ FORM
    # --------------------------------------------------

    with st.form("quiz_form"):

        for index, mcq in enumerate(questions):

            st.markdown(
                f"### Question {index + 1}: "
                f"{mcq['question']}"
            )

            options = mcq["options"]

            # Unique key for every question and quiz
            widget_key = (
                f"answer_{st.session_state.quiz_id}_{index}"
            )

            # No default answer selected
            st.radio(
                "Select your answer:",
                options=list(options.keys()),
                index=None,
                format_func=lambda key, opts=options:
                    f"{key}. {opts[key]}",
                key=widget_key,
                disabled=st.session_state.submitted
            )

            st.divider()

        submitted = st.form_submit_button(
            "Submit Quiz",
            use_container_width=True,
            disabled=st.session_state.submitted
        )

        # --------------------------------------------------
        # SAVE ACTUAL SELECTED ANSWERS
        # --------------------------------------------------

        if submitted:

            selected_answers = {}

            for index in range(len(questions)):

                widget_key = (
                    f"answer_{st.session_state.quiz_id}_{index}"
                )

                selected_answers[index] = (
                    st.session_state.get(widget_key)
                )

            # Check whether all questions are answered
            unanswered = [
                index + 1
                for index, answer in selected_answers.items()
                if answer is None
            ]

            if unanswered:

                st.warning(
                    "Please answer all questions before submitting. "
                    f"Unanswered questions: {unanswered}"
                )

            else:

                st.session_state.answers = selected_answers
                st.session_state.submitted = True

                st.rerun()


    # --------------------------------------------------
    # RESULTS SECTION
    # --------------------------------------------------

    if st.session_state.submitted:

        score = 0

        for index, mcq in enumerate(questions):

            user_answer = st.session_state.answers[index]

            if user_answer == mcq["answer"]:
                score += 1

        total_questions = len(questions)

        percentage = (
            score / total_questions
        ) * 100

        st.divider()

        st.header("🏆 Quiz Results")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Score",
            f"{score}/{total_questions}"
        )

        col2.metric(
            "Percentage",
            f"{percentage:.1f}%"
        )

        col3.metric(
            "Incorrect Answers",
            total_questions - score
        )

        # Performance message
        if percentage >= 80:

            st.success(
                "Excellent work! You have a strong understanding."
            )

        elif percentage >= 50:

            st.info(
                "Good effort! Revise the topics you missed."
            )

        else:

            st.warning(
                "Keep practising. Review the explanations below."
            )

        # --------------------------------------------------
        # ANSWER REVIEW
        # --------------------------------------------------

        st.subheader("📖 Answer Review")

        for index, mcq in enumerate(questions):

            user_answer = st.session_state.answers[index]

            correct_answer = mcq["answer"]

            options = mcq["options"]

            st.markdown(
                f"### Question {index + 1}: "
                f"{mcq['question']}"
            )

            # Display actual selected answer
            if user_answer == correct_answer:

                st.success(
                    f"Your answer: {user_answer}. "
                    f"{options[user_answer]}"
                )

            else:

                st.error(
                    f"Your answer: {user_answer}. "
                    f"{options[user_answer]}"
                )

                st.info(
                    f"Correct answer: {correct_answer}. "
                    f"{options[correct_answer]}"
                )

            # Explanation
            st.write(
                f"**Explanation:** {mcq['explanation']}"
            )

            st.divider()

        # --------------------------------------------------
        # GENERATE ANOTHER QUIZ
        # --------------------------------------------------

        if st.button(
            "🔄 Generate Another Quiz",
            use_container_width=True
        ):

            st.session_state.quiz = None
            st.session_state.submitted = False
            st.session_state.answers = {}

            st.rerun()


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Powered by Python, Streamlit and Google Gemini AI"
)
