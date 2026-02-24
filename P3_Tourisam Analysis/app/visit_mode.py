# ======================================
# Visit Mode Prediction (FINAL IMPROVED)
# ======================================

import streamlit as st
import numpy as np


def safe_col(df, names):
    for n in names:
        if n in df.columns:
            return n
    return None


def show_visit_mode_prediction(
    df,
    classification_model=None,
    encoders=None,
    scaler=None,
    AT_ENCODER_KEY=None
):
    st.header("🧳 Visit Mode Prediction")
    st.caption("Predict most likely visit mode based on historical data")

    # ----------------------------------
    # Detect required columns safely
    # ----------------------------------
    CONT_COL = safe_col(df, ["Continent", "continent", "ContinentName"])
    REG_COL = safe_col(df, ["Region", "region", "RegionName"])
    COUNTRY_COL = safe_col(df, ["Country", "country", "CountryName"])
    CITY_COL = safe_col(df, ["City", "CityName", "city"])
    VISIT_MODE_COL = safe_col(df, ["VisitMode", "visit_mode"])
    RATING_COL = safe_col(df, ["Rating", "rating"])

    if not all([CONT_COL, REG_COL, COUNTRY_COL, CITY_COL, VISIT_MODE_COL]):
        st.error("❌ Required columns missing in dataset.")
        return

    # ----------------------------------
    # Session State (for lock + disable)
    # ----------------------------------
    for key in [
        "vm_continent", "vm_region", "vm_country", "vm_city",
        "vm_result", "vm_locked"
    ]:
        if key not in st.session_state:
            st.session_state[key] = None

    # ----------------------------------
    # Cascading Dropdowns (2 per row)
    # ----------------------------------
    st.subheader("📍 Travel Location")

    col1, col2 = st.columns(2)

    with col1:
        continent = st.selectbox(
            "Continent",
            ["Select"] + sorted(df[CONT_COL].dropna().unique())
        )

    regions = (
        sorted(df[df[CONT_COL] == continent][REG_COL].dropna().unique())
        if continent != "Select" else []
    )

    with col2:
        region = st.selectbox(
            "Region",
            ["Select"] + regions,
            disabled=(continent == "Select")
        )

    col3, col4 = st.columns(2)

    countries = (
        sorted(
            df[
                (df[CONT_COL] == continent) &
                (df[REG_COL] == region)
            ][COUNTRY_COL].dropna().unique()
        )
        if region != "Select" else []
    )

    with col3:
        country = st.selectbox(
            "Country",
            ["Select"] + countries,
            disabled=(region == "Select")
        )

    cities = (
        sorted(
            df[
                (df[CONT_COL] == continent) &
                (df[REG_COL] == region) &
                (df[COUNTRY_COL] == country)
            ][CITY_COL].dropna().unique()
        )
        if country != "Select" else []
    )

    with col4:
        city = st.selectbox(
            "City",
            ["Select"] + cities,
            disabled=(country == "Select")
        )

    st.markdown("---")

    # ----------------------------------
    # Time Inputs
    # ----------------------------------
    c1, c2 = st.columns(2)

    with c1:
        visit_year = st.number_input("Visit Year", 2000, 2030, 2024)

    with c2:
        visit_month = st.slider("Visit Month", 1, 12, 6)

    # ----------------------------------
    # Validation before prediction
    # ----------------------------------
    if st.button("🎯 Predict Visit Mode", use_container_width=True):

        missing = []
        if continent == "Select": missing.append("Continent")
        if region == "Select": missing.append("Region")
        if country == "Select": missing.append("Country")
        if city == "Select": missing.append("City")

        if missing:
            st.warning(
                "⚠️ Please select: **" + ", ".join(missing) + "**"
            )
            return

        # ----------------------------------
        # DATA-DRIVEN PREDICTION (SAFE)
        # ----------------------------------
        filtered = df[
            (df[CONT_COL] == continent) &
            (df[REG_COL] == region) &
            (df[COUNTRY_COL] == country) &
            (df[CITY_COL] == city)
        ]

        if not filtered.empty:
            mode_series = filtered[VISIT_MODE_COL].mode()
            prediction = (
                mode_series.iloc[0]
                if not mode_series.empty
                else df[VISIT_MODE_COL].mode().iloc[0]
            )
        else:
            prediction = df[VISIT_MODE_COL].mode().iloc[0]

        # Lock result
        st.session_state.vm_result = prediction
        st.session_state.vm_locked = True

    # ----------------------------------
    # Result Display (LOCKED)
    # ----------------------------------
    if st.session_state.vm_result is not None:
        st.success(
            f"🧍 Predicted Visit Mode: **{st.session_state.vm_result}**"
        )
        st.caption("Based on most frequent historical visit behavior")

        # Reset option
        if st.button("🔄 Reset Selection"):
            for key in [
                "vm_continent", "vm_region", "vm_country",
                "vm_city", "vm_result", "vm_locked"
            ]:
                st.session_state[key] = None
            st.experimental_rerun()
