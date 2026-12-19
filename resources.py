
import streamlit as st

from utils import section_header, empty_state, page_footer


def render_resources():

    st.title("Learning Resources")
    st.write(
        "Collect and organize useful materials for your learning journey."
    )

    # Initialize resources
    if "resources" not in st.session_state:
        st.session_state["resources"] = []

    # Add resource section
    section_header(
        "Add a learning resource",
        "Save useful tutorials, websites, videos, and study materials."
    )

    with st.form("resource_form", clear_on_submit=True):

        title = st.text_input(
            "Resource title",
            placeholder="Example: Python Beginner Tutorial"
        )

        subject = st.text_input(
            "Subject",
            placeholder="Example: Python"
        )

        resource_type = st.selectbox(
            "Resource type",
            [
                "Video Tutorial",
                "Website",
                "PDF / Notes",
                "Documentation",
                "Online Course",
                "Other"
            ]
        )

        url = st.text_input(
            "Resource URL",
            placeholder="https://example.com"
        )

        description = st.text_area(
            "Description",
            placeholder="What will you learn from this resource?"
        )

        submitted = st.form_submit_button(
            "Save Resource",
            use_container_width=True
        )

        if submitted:

            if not title.strip() or not subject.strip() or not url.strip():
                st.warning(
                    "Please enter the title, subject, and resource URL."
                )

            elif not (
                url.strip().startswith("https://")
                or url.strip().startswith("http://")
            ):
                st.warning("Please enter a valid URL beginning with http:// or https://.")

            else:

                new_resource = {
                    "title": title.strip(),
                    "subject": subject.strip(),
                    "type": resource_type,
                    "url": url.strip(),
                    "description": description.strip()
                }

                st.session_state["resources"].append(new_resource)

                st.success("Resource saved successfully!")
                st.rerun()

    st.divider()

    # Display resources
    section_header(
        "Your saved resources",
        "Access the learning materials you have collected."
    )

    resources = st.session_state["resources"]

    if not resources:

        empty_state(
            "No resources saved yet. Add your first learning resource above."
        )

    else:

        # Search resources
        search = st.text_input(
            "Search resources",
            placeholder="Search by title or subject..."
        )

        # Filter by subject
        subjects = sorted(
            set(resource["subject"] for resource in resources)
        )

        selected_subject = st.selectbox(
            "Filter by subject",
            ["All Subjects"] + subjects
        )

        filtered_resources = []

        for resource in resources:

            matches_search = (
                search.lower() in resource["title"].lower()
                or search.lower() in resource["subject"].lower()
            )

            matches_subject = (
                selected_subject == "All Subjects"
                or resource["subject"] == selected_subject
            )

            if matches_search and matches_subject:
                filtered_resources.append(resource)

        if not filtered_resources:

            empty_state("No matching resources found.")

        else:

            for resource in filtered_resources:

                with st.container(border=True):

                    st.subheader(resource["title"])

                    st.caption(
                        f'{resource["subject"]} • {resource["type"]}'
                    )

                    if resource["description"]:
                        st.write(resource["description"])

                    st.link_button(
                        "Open Resource",
                        resource["url"]
                    )

                    if st.button(
                        "Delete Resource",
                        key=f'delete_{resources.index(resource)}'
                    ):

                        st.session_state["resources"].remove(resource)
                        st.rerun()

    page_footer()
