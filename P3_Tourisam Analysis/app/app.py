import streamlit as st

# --------------------------------------
# PAGE CONFIG (MUST BE FIRST)
# --------------------------------------
st.set_page_config(
    page_title="Tourism Experience Analytics",
    layout="wide"
)

# --------------------------------------
# SESSION STATE INIT
# --------------------------------------
if "theme" not in st.session_state:
    st.session_state.theme = "light"

if "app_loaded" not in st.session_state:
    st.session_state.app_loaded = False

if "last_section" not in st.session_state:
    st.session_state.last_section = None

if "show_section_loader" not in st.session_state:
    st.session_state.show_section_loader = False

# --------------------------------------
# INTERNAL IMPORTS
# --------------------------------------
from sidebar import show_sidebar
from theme import apply_theme
from screen_loader import show_global_loader
from db_connection import fetch_data

from dashboard import show_dashboard
from rating_prediction import show_rating_prediction
from visit_mode import show_visit_mode_prediction
from recommendation import show_recommendation

# ======================================
# SIDEBAR FIRST (THEME SET HERE)
# ======================================
section = show_sidebar()

# ======================================
# APPLY THEME AFTER SIDEBAR (CRITICAL)
# ======================================
apply_theme()

# --------------------------------------
# APP HEADER
# --------------------------------------
st.title("🌍 Tourism Experience Analytics")
st.subheader("Classification, Prediction & Recommendation System")

# ======================================
# APP-LEVEL LOADER (ONLY FIRST LOAD)
# ======================================
app_loader = None
if not st.session_state.app_loaded:
    app_loader = show_global_loader("Loading application data...")

@st.cache_data(show_spinner=False)
def load_data_from_mysql():
    query = "SELECT * FROM final_merged_data;"
    return fetch_data(query)

df = load_data_from_mysql()

if not st.session_state.app_loaded:
    app_loader.empty()
    st.session_state.app_loaded = True

# ======================================
# SECTION-LEVEL LOADER
# ======================================
section_loader = None
if st.session_state.last_section != section:
    st.session_state.show_section_loader = True
    st.session_state.last_section = section

if st.session_state.show_section_loader:
    section_loader = show_global_loader(f"Loading {section}...")

# ======================================
# ROUTING
# ======================================
if section == "Dashboard":
    show_dashboard(df, AT_COL=None)

elif section == "Rating Prediction":
    show_rating_prediction(df, None, None, None, None)

elif section == "Visit Mode Prediction":
    show_visit_mode_prediction(df, None, None, None, None)

elif section == "Recommendation System":
    show_recommendation(df)

# ======================================
# REMOVE SECTION LOADER
# ======================================
if section_loader:
    section_loader.empty()
    st.session_state.show_section_loader = False

# --------------------------------------
# FOOTER
# --------------------------------------
st.markdown("---")
st.caption("🌍 Tourism Experience Analytics | Clean UX & Smooth Interaction")
