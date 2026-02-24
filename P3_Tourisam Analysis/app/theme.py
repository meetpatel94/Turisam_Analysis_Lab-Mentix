import streamlit as st


def apply_theme():

    theme = st.session_state.get("theme", "light")

    if theme == "dark":
        bg = "#020617"
        sidebar_bg = "#020617"
        text = "#e5e7eb"
        muted = "#9ca3af"
        border = "#1e293b"
    else:
        bg = "#ffffff"
        sidebar_bg = "#ffffff"
        text = "#0f172a"
        muted = "#475569"
        border = "#e5e7eb"

    st.markdown(
        f"""
        <style>

        /* ================= APP BACKGROUND ================= */
        body, .stApp {{
            background-color: {bg};
            color: {text};
        }}

        /* ================= STREAMLIT HEADER ================= */
        header[data-testid="stHeader"] {{
            background-color: {bg} !important;
            border-bottom: 1px solid {border};
        }}

        div[data-testid="stToolbar"] {{
            background-color: {bg} !important;
        }}

        header[data-testid="stHeader"] * {{
            color: {text} !important;
        }}

        /* ================= SIDEBAR BACKGROUND ================= */
        section[data-testid="stSidebar"] {{
            background-color: {sidebar_bg} !important;
            border-right: 1px solid {border};
        }}

        /* ================= SIDEBAR TEXT FIX (IMPORTANT) ================= */
        section[data-testid="stSidebar"] * {{
            color: {text} !important;
        }}

        /* Sidebar captions / muted text */
        section[data-testid="stSidebar"] .stCaption {{
            color: {muted} !important;
        }}

        /* Radio & checkbox labels */
        section[data-testid="stSidebar"] label {{
            color: {text} !important;
        }}

        /* ================= GENERAL TEXT SAFETY ================= */
        p, span, label {{
            color: {text};
        }}

        </style>
        """,
        unsafe_allow_html=True
    )
