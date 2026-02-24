import streamlit as st


def show_sidebar():

    # -------------------------------
    # SESSION STATE DEFAULTS
    # -------------------------------
    if "theme" not in st.session_state:
        st.session_state.theme = "light"

    if "section" not in st.session_state:
        st.session_state.section = "Dashboard"

    with st.sidebar:

        # =====================================================
        # 🎛️ SIDEBAR LAYOUT VARIABLES (EASILY TUNABLE)
        # =====================================================
        st.markdown("""
        <style>
        :root {
            --sidebar-padding-top: 14px;
            --sidebar-padding-bottom: 14px;

            --section-gap: 12px;        /* space between sections */
            --bottom-gap: 16px;         /* gap before bottom area */

            --toggle-margin-top: 6px;
            --toggle-margin-bottom: 4px;
        }

        /* Sidebar base layout */
        section[data-testid="stSidebar"] > div:first-child {
            display: flex;
            flex-direction: column;
            height: 100vh;
            padding-top: var(--sidebar-padding-top);
            padding-bottom: var(--sidebar-padding-bottom);
        }

        /* Top content (scroll-free) */
        .sidebar-content {
            flex: 1;
        }

        /* Bottom appearance section */
        .sidebar-bottom {
            margin-top: var(--bottom-gap);
            padding-top: var(--section-gap);
            border-top: 1px solid rgba(150,150,150,0.25);
        }

        /* Headings */
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3 {
            margin-top: var(--section-gap);
            margin-bottom: 6px;
        }

        /* Caption */
        section[data-testid="stSidebar"] .stCaption {
            margin-top: 2px;
            margin-bottom: var(--section-gap);
        }

        /* Radio spacing */
        section[data-testid="stSidebar"] .stRadio {
            margin-top: 4px;
            margin-bottom: var(--section-gap);
        }

        /* Toggle spacing */
        section[data-testid="stSidebar"] .stToggle {
            margin-top: var(--toggle-margin-top);
            margin-bottom: var(--toggle-margin-bottom);
        }
        </style>
        """, unsafe_allow_html=True)

        # ===============================
        # TOP CONTENT
        # ===============================
        st.markdown('<div class="sidebar-content">', unsafe_allow_html=True)

        st.markdown("## 🌍 Tourism Analytics")
        st.caption("Experience Dashboard")

        st.markdown("---")

        # -------- Navigation --------
        st.markdown("### 🧭 Navigation")

        section = st.radio(
            "",
            [
                "📊 Dashboard",
                "⭐ Rating Prediction",
                "🧳 Visit Mode Prediction",
                "🎯 Recommendation System"
            ],
            index=[
                "Dashboard",
                "Rating Prediction",
                "Visit Mode Prediction",
                "Recommendation System"
            ].index(st.session_state.section),
            label_visibility="collapsed"
        )

        st.session_state.section = (
            section.replace("📊 ", "")
                   .replace("⭐ ", "")
                   .replace("🧳 ", "")
                   .replace("🎯 ", "")
        )

        st.markdown("</div>", unsafe_allow_html=True)

        # ===============================
        # BOTTOM – APPEARANCE
        # ===============================
        st.markdown('<div class="sidebar-bottom">', unsafe_allow_html=True)

        st.markdown("### 🎨 Appearance")

        theme_toggle = st.toggle(
            "",
            value=(st.session_state.theme == "dark"),
            key="theme_toggle"
        )

        st.session_state.theme = "dark" if theme_toggle else "light"

        st.markdown(
            "🌙 Dark Mode" if st.session_state.theme == "dark"
            else "☀️ Light Mode"
        )

        st.markdown("</div>", unsafe_allow_html=True)

    return st.session_state.section
