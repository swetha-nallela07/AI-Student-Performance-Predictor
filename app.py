import streamlit as st

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="AI Student Performance Predictor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================
# IMPORT PROJECT MODULES
# =====================================

from config import apply_theme

from dashboard import render_dashboard
from learning_path import render_learning_path
from resources import render_resources
from progress import render_progress
from assignments import render_assignments
from analytics import render_analytics
from practices import render_practices


# =====================================
# APPLY THEME
# =====================================

apply_theme()


# =====================================
# SESSION STATE
# =====================================

if "student_name" not in st.session_state:
    st.session_state["student_name"] = "Student"

if "current_page" not in st.session_state:
    st.session_state["current_page"] = "Dashboard"


# =====================================
# SIDEBAR NAVIGATION
# =====================================

with st.sidebar:

    # Compact branding with forced CSS
    st.html("""
        <style>
            #sidebar-branding {
                text-align: center !important;
                padding: 0 !important;
                margin: 0 !important;
            }

            #sidebar-branding .brand-icon {
                font-size: 16px !important;
                line-height: 1.2 !important;
                margin: 0 0 3px 0 !important;
            }

            #sidebar-branding h2 {
                font-size: 11px !important;
                font-weight: 600 !important;
                line-height: 1.3 !important;
                margin: 0 !important;
                padding: 0 !important;
                letter-spacing: 0.8px !important;
                color: #d5baff !important;
            }

            #sidebar-branding p {
                font-size: 8px !important;
                line-height: 1.3 !important;
                margin: 3px 0 0 0 !important;
                padding: 0 !important;
                color: #a99abd !important;
            }
        </style>

        <div id="sidebar-branding">
            <div class="brand-icon">🎓</div>
            <h2>STUDENT AI</h2>
            <p>Performance & Learning Platform</p>
        </div>
    """)

    st.divider()

    # Main menu heading
    st.html("""
        <p style="
            color:#a99abd;
            font-size:10px;
            font-weight:600;
            letter-spacing:2px;
            margin:0;
        ">
            MAIN MENU
        </p>
    """)

    # Navigation pages
    pages = {
        "Dashboard": "⌂",
        "Learning Path": "◈",
        "Resources": "▤",
        "Progress": "◷",
        "Assignments": "✓",
        "Analytics": "⌁",
        "Practices": "✦"
    }

    for page, symbol in pages.items():

        is_active = (
            st.session_state["current_page"] == page
        )

        if st.button(
            f"{symbol}   {page}",
            key=f"nav_{page}",
            use_container_width=True,
            type="primary" if is_active else "secondary"
        ):

            st.session_state["current_page"] = page
            st.rerun()

    st.divider()

    # Sidebar footer
    st.html("""
        <div style="
            padding:10px 5px;
            text-align:center;
            color:#a99abd;
            font-size:10px;
        ">
            AI Student Performance Predictor

            <br>

            <span style="color:#c4a5ff;">
                Learn • Improve • Achieve
            </span>
        </div>
    """)


# =====================================
# PAGE ROUTING
# =====================================

current_page = st.session_state["current_page"]

if current_page == "Dashboard":
    render_dashboard()

elif current_page == "Learning Path":
    render_learning_path()

elif current_page == "Resources":
    render_resources()

elif current_page == "Progress":
    render_progress()

elif current_page == "Assignments":
    render_assignments()

elif current_page == "Analytics":
    render_analytics()

elif current_page == "Practices":
    render_practices()

else:
    st.error("Page not found.")