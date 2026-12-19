
import streamlit as st

from utils import section_header, empty_state, page_footer


def render_learning_path():

    st.title("Learning Path")
    st.write(
        "Plan your learning, organize topics, and track what you complete."
    )

    # Initialize learning paths
    if "learning_paths" not in st.session_state:
        st.session_state["learning_paths"] = []

    section_header(
        "Create your learning path",
        "Add a subject and the topics you want to study."
    )

    with st.form("learning_path_form", clear_on_submit=True):

        subject = st.text_input(
            "Subject name",
            placeholder="Example: Python Programming"
        )

        topics_text = st.text_area(
            "Topics",
            placeholder="Enter one topic per line:\nVariables\nLoops\nFunctions"
        )

        submitted = st.form_submit_button(
            "Create Learning Path",
            use_container_width=True
        )

        if submitted:

            if not subject.strip() or not topics_text.strip():
                st.warning("Please enter a subject and at least one topic.")

            else:
                topics = [
                    topic.strip()
                    for topic in topics_text.splitlines()
                    if topic.strip()
                ]

                existing_subjects = [
                    path["subject"].lower()
                    for path in st.session_state["learning_paths"]
                ]

                if subject.strip().lower() in existing_subjects:
                    st.warning("This subject already exists.")

                else:
                    new_path = {
                        "subject": subject.strip(),
                        "topics": [
                            {
                                "name": topic,
                                "completed": False
                            }
                            for topic in topics
                        ]
                    }

                    st.session_state["learning_paths"].append(new_path)

                    st.success("Learning path created successfully!")
                    st.rerun()

    st.divider()

    section_header(
        "Your learning paths",
        "Update your progress as you complete each topic."
    )

    learning_paths = st.session_state["learning_paths"]

    if not learning_paths:
        empty_state(
            "No learning paths created yet. Create your first learning path above."
        )

    else:

        for path_index, path in enumerate(learning_paths):

            topics = path["topics"]
            total_topics = len(topics)

            completed_topics = sum(
                1 for topic in topics if topic["completed"]
            )

            progress = (
                completed_topics / total_topics
                if total_topics > 0 else 0
            )

            with st.container(border=True):

                st.subheader(path["subject"])

                st.progress(progress)

                st.caption(
                    f"{completed_topics} of {total_topics} topics completed"
                )

                for topic_index, topic in enumerate(topics):

                    completed = st.checkbox(
                        topic["name"],
                        value=topic["completed"],
                        key=f"learning_{path_index}_{topic_index}"
                    )

                    topic["completed"] = completed

                if st.button(
                    "Delete learning path",
                    key=f"delete_path_{path_index}"
                ):
                    st.session_state["learning_paths"].pop(path_index)
                    st.rerun()

    page_footer()
