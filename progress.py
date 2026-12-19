
import streamlit as st
import pandas as pd
from datetime import date

from utils import section_header, empty_state, page_footer


def render_progress():

    st.title("My Progress")
    st.write(
        "Monitor your study habits, daily learning hours, and academic progress."
    )

    # Initialize progress records
    if "study_records" not in st.session_state:
        st.session_state["study_records"] = []

    if "daily_study_goal" not in st.session_state:
        st.session_state["daily_study_goal"] = 4.0

    records = st.session_state["study_records"]

    # Study goal
    section_header(
        "Daily study goal",
        "Set a target for how many hours you want to study each day."
    )

    st.session_state["daily_study_goal"] = st.number_input(
        "Daily study target (hours)",
        min_value=0.5,
        max_value=24.0,
        value=float(st.session_state["daily_study_goal"]),
        step=0.5
    )

    st.divider()

    # Add study record
    section_header(
        "Record your study session",
        "Enter the actual time you spent studying."
    )

    with st.form("study_record_form", clear_on_submit=True):

        study_date = st.date_input(
            "Study date",
            value=date.today(),
            max_value=date.today()
        )

        subject = st.text_input(
            "Subject",
            placeholder="Example: Mathematics"
        )

        hours = st.number_input(
            "Hours studied",
            min_value=0.0,
            max_value=24.0,
            value=1.0,
            step=0.5
        )

        notes = st.text_area(
            "What did you study?",
            placeholder="Enter the topics you completed..."
        )

        submitted = st.form_submit_button(
            "Save Study Record",
            use_container_width=True
        )

        if submitted:

            if not subject.strip():
                st.warning("Please enter a subject.")

            elif hours <= 0:
                st.warning("Study hours must be greater than zero.")

            else:

                record = {
                    "date": study_date,
                    "subject": subject.strip(),
                    "hours": float(hours),
                    "notes": notes.strip()
                }

                st.session_state["study_records"].append(record)

                st.success("Study record saved successfully!")
                st.rerun()

    st.divider()

    # Progress overview
    section_header(
        "Progress overview",
        "Your study statistics based on recorded sessions."
    )

    records = st.session_state["study_records"]

    if not records:

        empty_state(
            "No study records available yet. Record your first study session to see your progress."
        )

    else:

        df = pd.DataFrame(records)

        total_hours = df["hours"].sum()
        total_sessions = len(df)
        average_hours = df.groupby("date")["hours"].sum().mean()

        today = date.today()

        today_hours = df[
            df["date"] == today
        ]["hours"].sum()

        goal = st.session_state["daily_study_goal"]

        goal_progress = min(today_hours / goal, 1.0)

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Study Hours",
            f"{total_hours:.1f} hrs"
        )

        col2.metric(
            "Study Sessions",
            total_sessions
        )

        col3.metric(
            "Daily Average",
            f"{average_hours:.1f} hrs"
        )

        st.subheader("Today's study progress")

        st.progress(goal_progress)

        st.caption(
            f"{today_hours:.1f} / {goal:.1f} hours completed"
        )

        if today_hours >= goal:
            st.success("Congratulations! You achieved today's study goal.")

        else:
            st.info(
                f"You have {max(goal - today_hours, 0):.1f} hours remaining today."
            )

        st.divider()

        # Study hours chart
        st.subheader("Study hours over time")

        daily_data = (
            df.groupby("date", as_index=False)["hours"]
            .sum()
            .sort_values("date")
        )

        st.bar_chart(
            daily_data.set_index("date")["hours"]
        )

        # Subject-wise study time
        st.subheader("Subject-wise study time")

        subject_data = (
            df.groupby("subject", as_index=False)["hours"]
            .sum()
            .sort_values("hours", ascending=False)
        )

        st.bar_chart(
            subject_data.set_index("subject")["hours"]
        )

        st.divider()

        # Study history
        st.subheader("Study history")

        history = df.copy()

        history["date"] = history["date"].astype(str)

        st.dataframe(
            history.sort_values("date", ascending=False),
            use_container_width=True,
            hide_index=True
        )

    page_footer()
