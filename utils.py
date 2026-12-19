import streamlit as st
import pandas as pd


# =====================================
# GLASS CARD
# =====================================

def glass_card(title, content):

    st.html(f"""
        <div class="glass-card">
            <h3 style="
                font-size:17px;
                margin-bottom:12px;
                color:#F8F5FF;
            ">{title}</h3>

            <div style="
                color:#C3B5D7;
                font-size:14px;
                line-height:1.7;
            ">{content}</div>
        </div>
    """)


# =====================================
# METRIC CARD
# =====================================

def metric_card(title, value, description=""):

    st.html(f"""
        <div class="metric-card">
            <div class="metric-label">{title}</div>
            <div class="metric-value">{value}</div>

            <div style="
                color:#AFA1C3;
                font-size:12px;
                margin-top:6px;
            ">{description}</div>
        </div>
    """)


# =====================================
# SECTION HEADER
# =====================================

def section_header(title, subtitle=None):

    st.html(f"""
        <div style="margin-top:25px; margin-bottom:15px;">

            <h3 style="
                color:#F8F5FF;
                font-size:19px;
                margin-bottom:4px;
            ">{title}</h3>

            <p style="
                color:#AFA1C3;
                font-size:13px;
            ">{subtitle or ""}</p>

        </div>
    """)


# =====================================
# LOAD CSV DATA
# =====================================

@st.cache_data
def load_data(file_path):

    try:
        return pd.read_csv(file_path)

    except FileNotFoundError:
        st.error(f"Data file not found: {file_path}")
        return pd.DataFrame()

    except Exception as error:
        st.error(f"Unable to load data: {error}")
        return pd.DataFrame()


# =====================================
# CALCULATE PERCENTAGE
# =====================================

def calculate_percentage(completed, total):

    if total <= 0:
        return 0

    return round(min((completed / total) * 100, 100), 2)


# =====================================
# EMPTY STATE
# =====================================

def empty_state(message):

    st.html(f"""
        <div class="glass-card"
             style="text-align:center; padding:35px;">

            <div style="
                font-size:30px;
                margin-bottom:10px;
            ">✨</div>

            <p style="
                color:#C3B5D7;
                font-size:14px;
            ">{message}</p>

        </div>
    """)


# =====================================
# FOOTER
# =====================================

def page_footer():

    st.html("""
        <div style="
            text-align:center;
            color:#8F829F;
            font-size:12px;
            padding:30px 0 10px 0;
        ">
            AI Student Performance Predictor<br>
            Academic Analysis & Learning Support System
        </div>
    """)