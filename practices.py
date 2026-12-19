
import streamlit as st
from datetime import datetime

from utils import section_header, empty_state, page_footer


# =====================================
# PRACTICE QUESTIONS
# =====================================

QUESTIONS = [
    {
        "subject": "Python",
        "question": "Which keyword is used to define a function in Python?",
        "options": ["function", "def", "define", "fun"],
        "answer": "def",
        "explanation": "The 'def' keyword is used to define a function in Python."
    },
    {
        "subject": "Python",
        "question": "Which data type stores key-value pairs?",
        "options": ["List", "Tuple", "Dictionary", "Set"],
        "answer": "Dictionary",
        "explanation": "A dictionary stores data in key-value pairs."
    },
    {
        "subject": "Python",
        "question": "Which symbol is used for single-line comments in Python?",
        "options": ["//", "#", "/*", "--"],
        "answer": "#",
        "explanation": "The hash symbol (#) is used for single-line comments."
    },
    {
        "subject": "Programming",
        "question": "What does CPU stand for?",
        "options": [
            "Central Processing Unit",
            "Computer Personal Unit",
            "Central Program Utility",
            "Control Processing User"
        ],
        "answer": "Central Processing Unit",
        "explanation": "CPU stands for Central Processing Unit."
    },
    {
        "subject": "Programming",
        "question": "Which of the following is a programming language?",
        "options": ["HTML", "Python", "CSS", "HTTP"],
        "answer": "Python",
        "explanation": "Python is a general-purpose programming language."
    },
    {
        "subject": "Computer Science",
        "question": "Which data structure follows FIFO?",
        "options": ["Stack", "Queue", "Tree", "Graph"],
        "answer": "Queue",
        "explanation": "A queue follows First In, First Out (FIFO)."
    }
]


# =====================================
# MAIN PRACTICE PAGE
# =====================================

def render_practices():

    st.title("Practice Zone")

    st.write(
        "Strengthen your knowledge through practice questions "
        "and test your understanding."
    )

    # Initialize history
    if "practice_history" not in st.session_state:
        st.session_state["practice_history"] = []

    if "practice_answers" not in st.session_state:
        st.session_state["practice_answers"] = {}

    # =================================
    # PRACTICE OVERVIEW
    # =================================

    section_header(
        "Your Practice Overview",
        "Review your practice activity."
    )

    history = st.session_state["practice_history"]

    total_attempts = len(history)

    average_score = (
        sum(item["score"] for item in history) / total_attempts
        if total_attempts > 0 else 0
    )

    best_score = (
        max(item["score"] for item in history)
        if total_attempts > 0 else 0
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Practice Attempts", total_attempts)

    col2.metric("Average Score", f"{average_score:.1f}%")

    col3.metric("Best Score", f"{best_score:.1f}%")

    st.divider()

    # =================================
    # SELECT PRACTICE
    # =================================

    section_header(
        "Start Practising",
        "Choose a subject and test your knowledge."
    )

    subjects = sorted(
        set(question["subject"] for question in QUESTIONS)
    )

    selected_subject = st.selectbox(
        "Choose Subject",
        subjects
    )

    selected_questions = [
        question
        for question in QUESTIONS
        if question["subject"] == selected_subject
    ]

    st.write(
        f"**{len(selected_questions)} questions available**"
    )

    # =================================
    # QUIZ
    # =================================

    with st.form("practice_quiz_form"):

        answers = []

        for index, question in enumerate(selected_questions):

            st.markdown(
                f"### Question {index + 1}"
            )

            st.write(question["question"])

            answer = st.radio(
                "Select your answer",
                question["options"],
                index=None,
                key=f"practice_{selected_subject}_{index}",
                label_visibility="collapsed"
            )

            answers.append(answer)

            st.divider()

        submitted = st.form_submit_button(
            "Submit Practice",
            use_container_width=True
        )

    # =================================
    # EVALUATE ANSWERS
    # =================================

    if submitted:

        if any(answer is None for answer in answers):

            st.warning(
                "Please answer all questions before submitting."
            )

        else:

            correct = 0

            results = []

            for index, question in enumerate(selected_questions):

                user_answer = answers[index]

                is_correct = (
                    user_answer == question["answer"]
                )

                if is_correct:
                    correct += 1

                results.append({
                    "question": question["question"],
                    "your_answer": user_answer,
                    "correct_answer": question["answer"],
                    "is_correct": is_correct,
                    "explanation": question["explanation"]
                })

            score = (
                correct / len(selected_questions)
            ) * 100

            attempt = {
                "subject": selected_subject,
                "score": score,
                "correct": correct,
                "total": len(selected_questions),
                "date": datetime.now().strftime(
                    "%d-%m-%Y %H:%M"
                )
            }

            st.session_state["practice_history"].append(attempt)

            st.session_state["latest_practice_result"] = {
                "score": score,
                "correct": correct,
                "total": len(selected_questions),
                "results": results,
                "subject": selected_subject
            }

            st.rerun()

    # =================================
    # LATEST RESULT
    # =================================

    latest_result = st.session_state.get(
        "latest_practice_result"
    )

    if latest_result:

        st.divider()

        section_header(
            "Latest Practice Result",
            f"Results for {latest_result['subject']}"
        )

        col1, col2 = st.columns(2)

        col1.metric(
            "Your Score",
            f"{latest_result['score']:.1f}%"
        )

        col2.metric(
            "Correct Answers",
            f"{latest_result['correct']} / {latest_result['total']}"
        )

        st.progress(
            latest_result["score"] / 100
        )

        if latest_result["score"] >= 80:

            st.success(
                "Excellent work! You have a strong understanding of these questions."
            )

        elif latest_result["score"] >= 50:

            st.info(
                "Good effort! Review the incorrect answers to improve further."
            )

        else:

            st.warning(
                "Keep practising. Revise the explanations and try again."
            )

        st.subheader("Answer Review")

        for index, result in enumerate(
            latest_result["results"]
        ):

            with st.container(border=True):

                st.write(
                    f"**Question {index + 1}:** {result['question']}"
                )

                if result["is_correct"]:

                    st.success("Correct answer!")

                else:

                    st.error("Incorrect answer.")

                st.write(
                    f"Your answer: {result['your_answer']}"
                )

                st.write(
                    f"Correct answer: {result['correct_answer']}"
                )

                st.caption(
                    f"Explanation: {result['explanation']}"
                )

    # =================================
    # PRACTICE HISTORY
    # =================================

    st.divider()

    section_header(
        "Practice History",
        "Review your previous practice attempts."
    )

    history = st.session_state["practice_history"]

    if not history:

        empty_state(
            "You haven't completed any practice sessions yet."
        )

    else:

        for attempt in reversed(history):

            with st.container(border=True):

                st.write(
                    f"**{attempt['subject']}**"
                )

                st.write(
                    f"Score: {attempt['score']:.1f}%"
                )

                st.caption(
                    f"Date: {attempt['date']}"
                )

    page_footer()
