
import streamlit as st

# =====================================
# APPLICATION CONFIGURATION
# =====================================

APP_NAME = "AI Student Performance Predictor"

PRIMARY_COLOR = "#A78BFA"
SECONDARY_COLOR = "#7C3AED"
BACKGROUND_COLOR = "#100B1D"
CARD_COLOR = "rgba(112, 76, 153, 0.16)"
TEXT_COLOR = "#F8F5FF"
MUTED_COLOR = "#B9AEC9"

# =====================================
# GLOBAL THEME
# =====================================

def apply_theme():

    st.markdown("""
    <style>

    @import url(
        'https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap'
    );

    /* Main application */

    .stApp {
        background:
            radial-gradient(
                circle at 15% 20%,
                rgba(112, 52, 151, 0.25),
                transparent 35%
            ),
            radial-gradient(
                circle at 85% 75%,
                rgba(92, 49, 155, 0.20),
                transparent 35%
            ),
            #100B1D;

        color: #F8F5FF;
        font-family: 'Poppins', sans-serif;
    }

    /* Main content */

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1450px;
    }

    /* Headings */

    h1, h2, h3, h4 {
        color: #F8F5FF !important;
        font-family: 'Poppins', sans-serif;
    }

    p, label, span {
        font-family: 'Poppins', sans-serif;
    }

    /* Glass cards */

    .glass-card {
        background: rgba(125, 91, 158, 0.13);
        border: 1px solid rgba(207, 180, 255, 0.17);
        border-radius: 18px;
        padding: 22px;
        backdrop-filter: blur(18px);
        box-shadow: 0 8px 30px rgba(0, 0, 0, 0.15);
    }

    /* Metric cards */

    .metric-card {
        background: rgba(135, 98, 175, 0.14);
        border: 1px solid rgba(205, 176, 255, 0.18);
        border-radius: 16px;
        padding: 20px;
        transition: 0.3s ease;
    }

    .metric-card:hover {
        border-color: rgba(192, 153, 255, 0.55);
        transform: translateY(-3px);
    }

    .metric-label {
        color: #C3B5D7;
        font-size: 13px;
    }

    .metric-value {
        color: #FFFFFF;
        font-size: 27px;
        font-weight: 600;
        margin-top: 8px;
    }

    /* Buttons */

    .stButton > button {
        background: linear-gradient(
            135deg,
            #A78BFA,
            #7C3AED
        );

        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px 22px;
        font-family: 'Poppins', sans-serif;
        font-weight: 500;
        transition: 0.3s ease;
    }

    .stButton > button:hover {
        box-shadow: 0 0 18px rgba(167, 139, 250, 0.4);
        border: none;
        color: white;
    }

    /* Sidebar */

    [data-testid="stSidebar"] {
        background: rgba(24, 15, 39, 0.96);
        border-right: 1px solid rgba(190, 150, 255, 0.15);
    }

    [data-testid="stSidebar"] * {
        color: #F0E9FF;
    }

    /* Inputs */

    .stTextInput input,
    .stNumberInput input,
    .stTextArea textarea {
        background: rgba(255, 255, 255, 0.06);
        color: white;
        border: 1px solid rgba(190, 150, 255, 0.25);
        border-radius: 10px;
    }

    /* Dividers */

    hr {
        border-color: rgba(190, 150, 255, 0.15);
    }

    /* Hide Streamlit branding */

    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    </style>
    """, unsafe_allow_html=True)


# =====================================
# REUSABLE PAGE HEADER
# =====================================

def page_header(title, subtitle):

    st.markdown(
        f"""
        <div style="margin-bottom:25px;">
            <h1 style="
                font-size:30px;
                font-weight:600;
                margin-bottom:5px;
            ">
                {title}
            </h1>

            <p style="
                color:#B9AEC9;
                font-size:14px;
            ">
                {subtitle}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
