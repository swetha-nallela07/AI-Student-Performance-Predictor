
import streamlit as st
import pandas as pd
from datetime import date

from utils import section_header, empty_state, page_footer


def render_assignments():

    st.title("Assignments")
    st.write(
        "Organize your academic tasks, manage deadlines, and track completed work."
    )

    # Initialize assignments
    if "assignments" not in st.session_state:
        st.session_state["assignments"] = []

    assignments = st.session_state["assignments"]

    # Assignment statistics
    section_header(
        "Assignment overview",
        "Get a quick overview of your academic tasks."
    )

    total = len(assignments)

    completed = sum(
        1 for task in assignments
        if task["status"] == "Completed"
    )

    pending = sum(
        1 for task in assignments
        if task["status"] == "Pending"
    )

    overdue = sum(
        1 for task in assignments
        if task["status"] != "Completed"
        and task["due_date"] < date.today()
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total", total)
    col2.metric("Completed", completed)
    col3.metric("Pending", pending)
    col4.metric("Overdue", overdue)

    st.divider()

    # Add assignment
    section_header(
        "Add new assignment",
        "Enter your assignment details and deadline."
    )

    with st.form("assignment_form", clear_on_submit=True):

        title = st.text_input(
            "Assignment title",
            placeholder="Example: Python Programming Assignment"
        )

        subject = st.text_input(
            "Subject",
            placeholder="Example: Python"
        )

        due_date = st.date_input(
            "Due date",
            value=date.today(),
            min_value=date.today()
        )

        description = st.text_area(
            "Description",
            placeholder="Enter assignment details..."
        )

        submitted = st.form_submit_button(
            "Add Assignment",
            use_container_width=True
        )

        if submitted:

            if not title.strip() or not subject.strip():
                st.warning("Please enter the assignment title and subject.")

            else:

                new_assignment = {
                    "title": title.strip(),
                    "subject": subject.strip(),
                    "due_date": due_date,
                    "description": description.strip(),
                    "status": "Pending"
                }

                st.session_state["assignments"].append(new_assignment)

                st.success("Assignment added successfully!")
                st.rerun()

    st.divider()

    # Display assignments
    section_header(
        "Your assignments",
        "Update the status of your academic tasks."
    )

    assignments = st.session_state["assignments"]

    if not assignments:

        empty_state(
            "You haven't added any assignments yet."
        )

    else:

        filter_status = st.selectbox(
            "Filter assignments",
            [
                "All",
                "Pending",
                "Completed",
                "Overdue"
            ]
        )

        for index, task in enumerate(assignments):

            is_overdue = (
                task["status"] != "Completed"
                and task["due_date"] < date.today()
            )

            if filter_status == "Pending" and task["status"] != "Pending":
                continue

            if filter_status == "Completed" and task["status"] != "Completed":
                continue

            if filter_status == "Overdue" and not is_overdue:
                continue

            with st.container(border=True):

                st.subheader(task["title"])

                st.caption(
                    f'{task["subject"]} | Due: {task["due_date"]}'
                )

                if task["description"]:
                    st.write(task["description"])

                if is_overdue:
                    st.error("Overdue")

                else:
                    st.info(task["status"])

                new_status = st.selectbox(
                    "Assignment status",
                    ["Pending", "Completed"],
                    index=(
                        1 if task["status"] == "Completed" else 0
                    ),
                    key=f"assignment_status_{index}"
                )

                st.session_state["assignments"][index]["status"] = new_status

                if st.button(
                    "Delete Assignment",
                    key=f"delete_assignment_{index}"
                ):

                    st.session_state["assignments"].pop(index)
                    st.rerun()

    page_footer()
