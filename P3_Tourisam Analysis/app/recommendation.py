# ======================================
# ENHANCED RECOMMENDATION SYSTEM (UI POLISHED)
# ======================================

import streamlit as st
import pandas as pd
import time
from sklearn.metrics.pairwise import cosine_similarity


def safe_col(df, names):
    for n in names:
        if n in df.columns:
            return n
    return None


def show_recommendation(df):
    st.header("🏖️ Smart Attraction Recommendation System")
    st.caption("Personalized, location-aware & explainable recommendations")

    # ----------------------------------
    # Detect columns
    # ----------------------------------
    USER_COL = safe_col(df, ["UserId", "user_id"])
    ATTR_ID_COL = safe_col(df, ["AttractionId", "attraction_id"])
    ATTR_NAME_COL = safe_col(df, ["Attraction", "AttractionName", "attraction_name"])
    RATING_COL = safe_col(df, ["Rating", "rating"])
    VISIT_MODE_COL = safe_col(df, ["VisitMode", "visit_mode"])

    CONT_COL = safe_col(df, ["Continent", "continent"])
    REG_COL = safe_col(df, ["Region", "region"])
    COUNTRY_COL = safe_col(df, ["Country", "country"])
    CITY_COL = safe_col(df, ["City", "CityName", "city"])

    if not all([USER_COL, ATTR_ID_COL, RATING_COL]):
        st.error("Required columns missing for recommendation system.")
        return

    # ----------------------------------
    # Loader while UI initializes
    # ----------------------------------
    with st.spinner("🔄 Loading recommendation engine..."):
        time.sleep(0.5)

    # ----------------------------------
    # LOCATION FILTERS (COMPACT)
    # ----------------------------------
    st.subheader("📍 Location Filters")
    filtered_df = df.copy()

    col1, col2 = st.columns(2)

    with col1:
        if CONT_COL:
            continent = st.selectbox(
                "Continent",
                ["All"] + sorted(df[CONT_COL].dropna().unique()),
                key="rec_continent"
            )
            if continent != "All":
                filtered_df = filtered_df[filtered_df[CONT_COL] == continent]

    with col2:
        if REG_COL:
            region = st.selectbox(
                "Region",
                ["All"] + sorted(filtered_df[REG_COL].dropna().unique()),
                key="rec_region"
            )
            if region != "All":
                filtered_df = filtered_df[filtered_df[REG_COL] == region]

    col3, col4 = st.columns(2)

    with col3:
        if COUNTRY_COL:
            country = st.selectbox(
                "Country",
                ["All"] + sorted(filtered_df[COUNTRY_COL].dropna().unique()),
                key="rec_country"
            )
            if country != "All":
                filtered_df = filtered_df[filtered_df[COUNTRY_COL] == country]

    with col4:
        if CITY_COL:
            city = st.selectbox(
                "City",
                ["All"] + sorted(filtered_df[CITY_COL].dropna().unique()),
                key="rec_city"
            )
            if city != "All":
                filtered_df = filtered_df[filtered_df[CITY_COL] == city]

    st.markdown("---")

    # ----------------------------------
    # USER PREFERENCES (COMPACT)
    # ----------------------------------
    st.subheader("👤 User Preferences")

    c1, c2 = st.columns(2)

    with c1:
        user_id = st.selectbox(
            "User",
            sorted(filtered_df[USER_COL].unique()),
            key="rec_user"
        )

        min_rating = st.slider(
            "Minimum Rating ⭐",
            1.0, 5.0, 3.5, 0.1
        )

    with c2:
        if VISIT_MODE_COL:
            preferred_mode = st.selectbox(
                "Travel Type",
                ["Any"] + sorted(filtered_df[VISIT_MODE_COL].unique()),
                key="rec_mode"
            )
        else:
            preferred_mode = "Any"

        top_n = st.slider(
            "Recommendations",
            3, 10, 5
        )

    st.markdown("---")

    # ----------------------------------
    # RECOMMEND BUTTON
    # ----------------------------------
    if st.button("🎯 Get Smart Recommendations", use_container_width=True):
        with st.spinner("✨ Analyzing preferences & finding best attractions..."):

            work_df = filtered_df.copy()
            work_df = work_df[work_df[RATING_COL] >= min_rating]

            if preferred_mode != "Any" and VISIT_MODE_COL:
                work_df = work_df[work_df[VISIT_MODE_COL] == preferred_mode]

            ui_df = work_df[[USER_COL, ATTR_ID_COL, RATING_COL]]

            user_item = ui_df.pivot_table(
                index=USER_COL,
                columns=ATTR_ID_COL,
                values=RATING_COL,
                aggfunc="mean"
            ).fillna(0)

            # -------- Cold Start --------
            if user_id not in user_item.index or user_item.loc[user_id].sum() == 0:
                st.info("🆕 New user detected — showing popular attractions")

                popular = (
                    work_df
                    .groupby(ATTR_ID_COL)[RATING_COL]
                    .mean()
                    .sort_values(ascending=False)
                    .head(top_n)
                )

                rec_ids = popular.index.tolist()
                rec_scores = popular.values.tolist()
                reasons = ["Popular among travelers in this location"] * len(rec_ids)

            # -------- Hybrid Logic --------
            else:
                sim = cosine_similarity(user_item)
                sim_df = pd.DataFrame(sim, index=user_item.index, columns=user_item.index)

                similar_users = (
                    sim_df[user_id]
                    .sort_values(ascending=False)
                    .iloc[1:6]
                    .index
                )

                personalized = user_item.loc[similar_users].mean()
                visited = user_item.loc[user_id]
                visited = visited[visited > 0].index
                personalized = personalized.drop(index=visited, errors="ignore")

                popular = work_df.groupby(ATTR_ID_COL)[RATING_COL].mean()

                hybrid = (
                    0.6 * personalized.reindex(popular.index).fillna(0) +
                    0.4 * popular
                ).sort_values(ascending=False).head(top_n)

                rec_ids = hybrid.index.tolist()
                rec_scores = hybrid.values.tolist()
                reasons = ["Based on similar users & popularity"] * len(rec_ids)

        # ----------------------------------
        # DISPLAY RESULTS (CARDS)
        # ----------------------------------
        st.subheader("✨ Recommended Attractions")

        for i in range(len(rec_ids)):
            with st.container():
                title = (
                    work_df[work_df[ATTR_ID_COL] == rec_ids[i]][ATTR_NAME_COL].iloc[0]
                    if ATTR_NAME_COL else f"Attraction {rec_ids[i]}"
                )
                st.markdown(f"### 🏝️ {title}")
                st.write(f"⭐ Score: **{round(rec_scores[i], 2)}**")
                st.caption(f"💡 {reasons[i]}")
                st.markdown("---")
