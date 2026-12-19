import streamlit as st
import pandas as pd

from datetime import date, datetime, timedelta
from html import escape

from utils import (
    metric_card,
    section_header,
    glass_card,
    empty_state,
    page_footer
)


# =====================================
# DASHBOARD DATA CALCULATIONS
# =====================================

def get_dashboard_data():

    study_records = st.session_state.get("study_records", [])
    learning_paths = st.session_state.get("learning_paths", [])
    practice_history = st.session_state.get("practice_history", [])
    assignments = st.session_state.get("assignments", [])

    # ---------------------------------
    # Total study hours
    # ---------------------------------

    total_study_hours = sum(
        float(record.get("hours", 0))
        for record in study_records
    )

    # ---------------------------------
    # Completed learning topics
    # ---------------------------------

    completed_lessons = sum(
        1
        for path in learning_paths
        for topic in path.get("topics", [])
        if topic.get("completed", False)
    )

    # ---------------------------------
    # Today's study hours
    # ---------------------------------

    today = date.today()

    today_hours = 0

    for record in study_records:

        record_date = record.get("date")

        if isinstance(record_date, datetime):
            record_date = record_date.date()

        elif isinstance(record_date, str):

            try:
                record_date = date.fromisoformat(record_date)
            except ValueError:
                continue

        if record_date == today:
            today_hours += float(record.get("hours", 0))

    # ---------------------------------
    # Daily study goal
    # ---------------------------------

    daily_goal = float(
        st.session_state.get("daily_study_goal", 0)
    )

    # ---------------------------------
    # Average practice score
    # ---------------------------------

    average_score = (
        sum(
            float(item.get("score", 0))
            for item in practice_history
        ) / len(practice_history)
        if practice_history else 0
    )

    # ---------------------------------
    # Study streak
    # ---------------------------------

    study_dates = set()

    for record in study_records:

        record_date = record.get("date")

        if isinstance(record_date, datetime):
            record_date = record_date.date()

        elif isinstance(record_date, str):

            try:
                record_date = date.fromisoformat(record_date)
            except ValueError:
                continue

        if isinstance(record_date, date):
            study_dates.add(record_date)

    streak = 0
    check_date = today

    if today not in study_dates:
        check_date = today - timedelta(days=1)

    while check_date in study_dates:
        streak += 1
        check_date -= timedelta(days=1)

    # ---------------------------------
    # Upcoming assignments
    # ---------------------------------

    upcoming_tasks = [
        task
        for task in assignments
        if task.get("status") != "Completed"
    ]

    def assignment_sort_key(task):

        due_date = task.get("due_date")

        if isinstance(due_date, datetime):
            return due_date.date()

        if isinstance(due_date, date):
            return due_date

        if isinstance(due_date, str):

            try:
                return date.fromisoformat(due_date)
            except ValueError:
                return date.max

        return date.max

    upcoming_tasks.sort(key=assignment_sort_key)

    # ---------------------------------
    # Subject-wise study hours
    # ---------------------------------

    subject_hours = {}

    for record in study_records:

        subject = str(record.get("subject", "Other"))

        subject_hours[subject] = (
            subject_hours.get(subject, 0)
            + float(record.get("hours", 0))
        )

    # ---------------------------------
    # Subject-wise practice scores
    # ---------------------------------

    subject_scores = {}

    for item in practice_history:

        subject = str(item.get("subject", "Other"))

        subject_scores.setdefault(subject, []).append(
            float(item.get("score", 0))
        )

    subject_averages = {
        subject: sum(scores) / len(scores)
        for subject, scores in subject_scores.items()
        if scores
    }

    # ---------------------------------
    # Intelligent insights
    # ---------------------------------

    insights = []

    if study_records:

        if today_hours == 0:

            insights.append(
                "You haven't recorded a study session today. "
                "Try setting aside some time for learning."
            )

        elif daily_goal > 0 and today_hours >= daily_goal:

            insights.append(
                "You've achieved your daily study goal. "
                "Great consistency!"
            )

        elif daily_goal > 0:

            remaining = daily_goal - today_hours

            insights.append(
                f"You have {remaining:.1f} study hours remaining "
                "to reach today's goal."
            )

    if learning_paths:

        total_topics = sum(
            len(path.get("topics", []))
            for path in learning_paths
        )

        if total_topics > 0:

            insights.append(
                f"You have completed {completed_lessons} "
                f"out of {total_topics} learning topics."
            )

    if practice_history:

        insights.append(
            f"Your average practice score is "
            f"{average_score:.1f}%."
        )

    if upcoming_tasks:

        insights.append(
            f"You have {len(upcoming_tasks)} "
            "assignments remaining."
        )

    return {
        "streak": streak,
        "lessons_completed": completed_lessons,
        "study_hours": total_study_hours,
        "success_rate": average_score,
        "today_hours": today_hours,
        "daily_goal": daily_goal,
        "upcoming_tasks": upcoming_tasks,
        "subject_hours": subject_hours,
        "subject_scores": subject_averages,
        "insights": insights
    }


# =====================================
# DASHBOARD PAGE
# =====================================

def render_dashboard():

    data = get_dashboard_data()

    # ---------------------------------
    # Welcome section
    # ---------------------------------

    student_name = escape(
        str(st.session_state.get("student_name", "Student"))
    )

    st.html(f"""
        <div style="
            padding:25px;
            border-radius:20px;
            background:linear-gradient(
                120deg,
                rgba(112,70,160,0.35),
                rgba(65,39,100,0.15)
            );
            border:1px solid rgba(190,150,255,0.2);
            margin-bottom:25px;
        ">

            <h1 style="
                font-size:29px;
                color:#F8F5FF;
            ">
                Welcome back, {student_name}! ✨
            </h1>

            <p style="
                color:#C3B5D7;
                font-size:14px;
            ">
                Every small step contributes to your
                academic growth. Let's see how you're doing.
            </p>

        </div>
    """)

    # ---------------------------------
    # Student activity statistics
    # ---------------------------------

    section_header(
        "Your Activity",
        "A quick overview of your academic activities"
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        metric_card(
            "Study Streak",
            f'{data["streak"]} Days',
            "Consecutive study days"
        )

    with col2:
        metric_card(
            "Lessons Completed",
            data["lessons_completed"],
            "Completed learning topics"
        )

    with col3:
        metric_card(
            "Study Time",
            f'{data["study_hours"]:.1f} Hrs',
            "Recorded study hours"
        )

    with col4:
        metric_card(
            "Success Rate",
            f'{data["success_rate"]:.1f}%',
            "Average practice score"
        )

    # ---------------------------------
    # Performance overview
    # ---------------------------------

    section_header(
        "Performance Overview",
        "Understand your academic progress"
    )

    col1, col2 = st.columns([1.5, 1])

    with col1:

        glass_card(
            "Academic Performance",
            "Your practice performance across subjects."
        )

        if data["subject_scores"]:

            chart_data = pd.DataFrame({
                "Subject": list(data["subject_scores"].keys()),
                "Average Score": list(data["subject_scores"].values())
            })

            st.bar_chart(
                chart_data.set_index("Subject")
            )

        else:

            empty_state(
                "Complete practice sessions to view "
                "your subject-wise performance."
            )

    with col2:

        glass_card(
            "Performance Summary",
            "Your latest machine-learning prediction."
        )

        prediction_result = st.session_state.get(
            "prediction_result"
        )

        if prediction_result:

            prediction = escape(
                str(
                    prediction_result.get(
                        "prediction", "Not Available"
                    )
                )
            )

            st.html(f"""
                <div style="
                    text-align:center;
                    padding:25px 10px;
                ">

                    <p style="color:#B9AEC9;">
                        Latest Prediction
                    </p>

                    <h1 style="
                        color:#B99AFF;
                        font-size:30px;
                    ">
                        {prediction}
                    </h1>

                </div>
            """)

        else:

            empty_state(
                "Complete your academic analysis "
                "to view your prediction."
            )

    # ---------------------------------
    # Daily study progress
    # ---------------------------------

    section_header(
        "Daily Study Progress",
        "Track your daily learning goals"
    )

    col1, col2 = st.columns([1, 1])

    with col1:

        completed = data["today_hours"]
        goal = data["daily_goal"]

        if goal > 0:

            progress = min(completed / goal, 1.0)

            st.html("""
                <div class="glass-card">
                    <h3>Today's Study Goal</h3>
                </div>
            """)

            st.progress(progress)

            st.html(f"""
                <p style="color:#C3B5D7;">
                    {completed:.1f} of {goal:.1f}
                    study hours completed
                </p>
            """)

        else:

            empty_state(
                "Set a daily study goal to track your progress."
            )

    with col2:

        glass_card(
            "Keep Going!",
            "Consistency is an important part of "
            "academic improvement. Set realistic "
            "goals and work towards them regularly."
        )

    # ---------------------------------
    # Upcoming assignments
    # ---------------------------------

    section_header(
        "Upcoming Tasks",
        "Keep track of your academic responsibilities"
    )

    tasks = data["upcoming_tasks"]

    if tasks:

        for task in tasks[:5]:

            with st.container(border=True):

                col1, col2 = st.columns([3, 1])

                with col1:

                    title = escape(
                        str(task.get("title", "Untitled"))
                    )

                    subject = escape(
                        str(task.get("subject", "Not specified"))
                    )

                    due_date = escape(
                        str(task.get("due_date", "Not specified"))
                    )

                    st.markdown(f"**{title}**")

                    st.caption(f"Subject: {subject}")

                    st.caption(f"Due date: {due_date}")

                with col2:

                    status = escape(
                        str(task.get("status", "Pending"))
                    )

                    st.caption(status)

    else:

        empty_state(
            "No pending assignments. Add an assignment "
            "to see it here."
        )

    # ---------------------------------
    # Intelligent insights
    # ---------------------------------

    section_header(
        "Intelligent Insights",
        "Academic observations and improvement guidance"
    )

    insights = data["insights"]

    if insights:

        for insight in insights:

            glass_card(
                "Academic Insight ✨",
                insight
            )

    else:

        empty_state(
            "Insights will appear when you start recording "
            "your academic activities."
        )

    # ---------------------------------
    # Subject-wise progress
    # ---------------------------------

    section_header(
        "Subject-wise Progress",
        "Explore your study time by subject"
    )

    subjects = data["subject_hours"]

    if subjects:

        maximum_hours = max(subjects.values())

        for subject, hours in subjects.items():

            safe_subject = escape(str(subject))

            st.markdown(f"**{safe_subject}**")

            progress = (
                hours / maximum_hours
                if maximum_hours > 0 else 0
            )

            st.progress(progress)

            st.caption(
                f"{hours:.1f} study hours"
            )

    else:

        empty_state(
            "Subject-wise progress will appear "
            "when you record study sessions."
        )

    # ---------------------------------
    # Footer
    # ---------------------------------

    page_footer()
