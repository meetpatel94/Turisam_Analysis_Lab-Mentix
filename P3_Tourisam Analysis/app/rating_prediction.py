# ======================================
# Rating Prediction (FINAL STABLE VERSION)
# ======================================

import streamlit as st
import numpy as np
import time


def safe_col(df, names):
    for n in names:
        if n in df.columns:
            return n
    return None


def show_rating_prediction(
    df,
    regression_model,
    encoders,
    scaler=None,
    AT_ENCODER_KEY=None
):
    st.header("⭐ Rating Prediction")
    st.caption("Predict expected rating based on travel details")

    # ----------------------------------
    # Detect columns safely
    # ----------------------------------
    CONT_COL = safe_col(df, ["Continent", "continent", "ContinentName"])
    REG_COL = safe_col(df, ["Region", "region", "RegionName"])
    COUNTRY_COL = safe_col(df, ["Country", "country", "CountryName"])
    CITY_COL = safe_col(df, ["City", "CityName", "city"])
    RATING_COL = safe_col(df, ["Rating", "rating"])

    if not all([CONT_COL, REG_COL, COUNTRY_COL, CITY_COL, RATING_COL]):
        st.error("❌ Required columns missing in dataset")
        return

    # ----------------------------------
    # SESSION STATE (for disable logic)
    # ----------------------------------
    for key in ["continent", "region", "country", "city"]:
        if key not in st.session_state:
            st.session_state[key] = None

    # ----------------------------------
    # UI – Cascading Dropdowns
    # ----------------------------------
    st.subheader("📍 Travel Location")

    col1, col2 = st.columns(2)

    with col1:
        continent = st.selectbox(
            "Continent",
            options=["Select"] + sorted(df[CONT_COL].dropna().unique()),
            index=0
        )

    if continent != "Select":
        st.session_state.continent = continent

    regions = (
        sorted(df[df[CONT_COL] == continent][REG_COL].dropna().unique())
        if continent != "Select"
        else []
    )

    with col2:
        region = st.selectbox(
            "Region",
            options=["Select"] + regions,
            disabled=(continent == "Select")
        )

    if region != "Select":
        st.session_state.region = region

    col3, col4 = st.columns(2)

    countries = (
        sorted(
            df[
                (df[CONT_COL] == continent)
                & (df[REG_COL] == region)
            ][COUNTRY_COL].dropna().unique()
        )
        if region != "Select"
        else []
    )

    with col3:
        country = st.selectbox(
            "Country",
            options=["Select"] + countries,
            disabled=(region == "Select")
        )

    if country != "Select":
        st.session_state.country = country

    cities = (
        sorted(
            df[
                (df[CONT_COL] == continent)
                & (df[REG_COL] == region)
                & (df[COUNTRY_COL] == country)
            ][CITY_COL].dropna().unique()
        )
        if country != "Select"
        else []
    )

    with col4:
        city = st.selectbox(
            "City",
            options=["Select"] + cities,
            disabled=(country == "Select")
        )

    if city != "Select":
        st.session_state.city = city

    st.markdown("---")

    # ----------------------------------
    # Visit Info
    # ----------------------------------
    c1, c2 = st.columns(2)

    with c1:
        visit_year = st.number_input("Visit Year", 2000, 2030, 2024)

    with c2:
        visit_month = st.slider("Visit Month", 1, 12, 6)

    # ----------------------------------
    # Validation before prediction
    # ----------------------------------
    if st.button("🎯 Predict Rating", use_container_width=True):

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
        # Prediction / Fallback Logic
        # ----------------------------------
        with st.spinner("🔮 Predicting rating..."):
            time.sleep(0.7)

            avg_rating = (
                df[
                    (df[CONT_COL] == continent)
                    & (df[REG_COL] == region)
                    & (df[COUNTRY_COL] == country)
                    & (df[CITY_COL] == city)
                ][RATING_COL]
                .mean()
            )

            if avg_rating is None or np.isnan(avg_rating):
                avg_rating = df[RATING_COL].mean()

            avg_rating = round(float(avg_rating), 2)

            st.success(f"⭐ Estimated Rating: **{avg_rating} / 5**")
            st.caption("Based on historical user ratings")
