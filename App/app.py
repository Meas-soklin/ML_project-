# import os
# import joblib
# import pandas as pd
# import streamlit as st

# st.set_page_config(
#     page_title="Engagement Tier Predictor",
#     page_icon="📊",
#     layout="wide",
# )

# # ---------------------------------------------------------------------------
# # 1. Model Registry
# # ---------------------------------------------------------------------------

# MODEL_REGISTRY = {
#     "Decision Tree (Sokeng)": os.path.join("Results", "decision_tree_pipeline.joblib"),
#     "K-Nearest Neighbors (Kanika)": os.path.join("Results", "kanika_knn_pipeline.joblib"),
#     "Gaussian Naive Bayes(Anna)": os.path.join("Results", "gaussian_nb_pipeline.joblib"),
# }


# @st.cache_resource
# def load_model(path: str):
#     return joblib.load(path)


# def derive_influencer_tier(followers: int) -> str:
#     if followers < 1000:
#         return "Nano-tier"
#     elif followers < 10000:
#         return "Micro-tier"
#     elif followers < 100000:
#         return "Mid-tier"
#     elif followers < 1000000:
#         return "Macro-tier"
#     return "Mega-tier"


# # ---------------------------------------------------------------------------
# # 2. Quick-Fill Presets for Easy Testing & Live Demos
# # ---------------------------------------------------------------------------
# PRESETS = {
#     "Viral Creator Post": {
#         "follower_count": 250000,
#         "platform": "TikTok",
#         "is_verified": True,
#         "content_type": "Video",
#         "category": "Entertainment",
#         "content_length": 180,
#         "hashtag_count": 5,
#         "has_media": True,
#         "sentiment": "Positive",
#         "day_of_week": "Friday",
#         "hour_of_day": 20,
#     },
#     "Average Mid-Size Post": {
#         "follower_count": 25000,
#         "platform": "Instagram",
#         "is_verified": False,
#         "content_type": "Carousel",
#         "category": "Lifestyle",
#         "content_length": 120,
#         "hashtag_count": 4,
#         "has_media": True,
#         "sentiment": "Neutral",
#         "day_of_week": "Wednesday",
#         "hour_of_day": 14,
#     },
#     "New Small Account": {
#         "follower_count": 450,
#         "platform": "Facebook",
#         "is_verified": False,
#         "content_type": "Text",
#         "category": "Tech",
#         "content_length": 45,
#         "hashtag_count": 1,
#         "has_media": False,
#         "sentiment": "Negative",
#         "day_of_week": "Tuesday",
#         "hour_of_day": 4,
#     },
# }

# if "form_state" not in st.session_state:
#     st.session_state.form_state = PRESETS["Average Mid-Size Post"].copy()


# def apply_preset(preset_name: str):
#     st.session_state.form_state = PRESETS[preset_name].copy()


# # ---------------------------------------------------------------------------
# # 3. Sidebar: Model Selection & Guide
# # ---------------------------------------------------------------------------
# with st.sidebar:
#     st.header("⚙️ Model Settings")
#     model_choice = st.selectbox("Select ML Model", list(MODEL_REGISTRY.keys()))
#     model_path = MODEL_REGISTRY[model_choice]

#     if os.path.exists(model_path):
#         st.success(f"Loaded: `{model_path}`")
#     else:
#         st.warning(f"Missing file: `{model_path}`")

#     st.divider()
#     st.markdown(
#         "**How it works**\n"
#         "1. Pick a **Quick Preset** or customize the 3 tabs.\n"
#         "2. Click **Predict Engagement Tier**.\n"
#         "3. View the predicted tier (`Low`, `Medium`, `High`) and confidence breakdown."
#     )

# # ---------------------------------------------------------------------------
# # 4. Header & Quick Preset Buttons
# # ---------------------------------------------------------------------------
# st.title("📊 Social Media Engagement Tier Predictor")
# st.caption("Configure creator and post attributes below—or load a sample scenario in one click.")

# st.markdown("**Quick Fill Sample Scenarios:**")
# p_col1, p_col2, p_col3, _ = st.columns([1.2, 1.3, 1.2, 2.3])
# with p_col1:
#     st.button("🔥 Viral Creator Post", on_click=apply_preset, args=("Viral Creator Post",), use_container_width=True)
# with p_col2:
#     st.button("⚖️ Average Mid-Size Post", on_click=apply_preset, args=("Average Mid-Size Post",), use_container_width=True)
# with p_col3:
#     st.button("🌱 New Small Account", on_click=apply_preset, args=("New Small Account",), use_container_width=True)

# st.divider()

# # ---------------------------------------------------------------------------
# # 5. Organized Input Tabs
# # ---------------------------------------------------------------------------
# state = st.session_state.form_state

# PLATFORMS = ["TikTok", "Instagram", "Facebook", "YouTube", "Twitter"]
# CONTENT_TYPES = ["Video", "Image", "Carousel", "Text", "Reel", "Story"]
# CATEGORIES = ["Travel", "Tech", "Lifestyle", "Food", "Fashion", "Education", "Entertainment"]
# SENTIMENTS = ["Positive", "Neutral", "Negative"]
# DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

# tab_creator, tab_content, tab_timing = st.tabs([
#     "👤 1. Creator Profile",
#     "📝 2. Post Content",
#     "⏰ 3. Timing & Context",
# ])

# with tab_creator:
#     c1, c2 = st.columns(2)
#     with c1:
#         follower_count = st.number_input(
#             "Follower Count",
#             min_value=0,
#             value=int(state["follower_count"]),
#             step=500,
#             help="Total followers on the selected platform.",
#         )
#         platform = st.selectbox(
#             "Platform",
#             PLATFORMS,
#             index=PLATFORMS.index(state["platform"]),
#         )
#     with c2:
#         is_verified_bool = st.toggle(
#             "Verified Account",
#             value=bool(state["is_verified"]),
#         )

# with tab_content:
#     c1, c2 = st.columns(2)
#     with c1:
#         content_type = st.selectbox(
#             "Content Type",
#             CONTENT_TYPES,
#             index=CONTENT_TYPES.index(state["content_type"]),
#         )
#         category = st.selectbox(
#             "Content Category",
#             CATEGORIES,
#             index=CATEGORIES.index(state["category"]),
#         )
#         has_media_bool = st.toggle(
#             "Includes Media (Image / Video)",
#             value=bool(state["has_media"]),
#         )
#     with c2:
#         content_length = st.slider(
#             "Caption / Content Length (characters)",
#             min_value=1,
#             max_value=1000,
#             value=int(state["content_length"]),
#         )
#         hashtag_count = st.slider(
#             "Hashtag Count",
#             min_value=0,
#             max_value=30,
#             value=int(state["hashtag_count"]),
#         )

# with tab_timing:
#     c1, c2 = st.columns(2)
#     with c1:
#         day_of_week = st.selectbox(
#             "Day of Week",
#             DAYS,
#             index=DAYS.index(state["day_of_week"]),
#         )
#         hour_of_day = st.slider(
#             "Posting Hour (24-hour format)",
#             min_value=0,
#             max_value=23,
#             value=int(state["hour_of_day"]),
#         )
#     with c2:
#         sentiment = st.radio(
#             "Post Sentiment",
#             SENTIMENTS,
#             index=SENTIMENTS.index(state["sentiment"]),
#             horizontal=True,
#         )

# st.write("")
# predict_clicked = st.button("🚀 Predict Engagement Tier", type="primary", use_container_width=True)

# # ---------------------------------------------------------------------------
# # 6. Prediction & Visual Result Display
# # ---------------------------------------------------------------------------
# if predict_clicked:
#     if not os.path.exists(model_path):
#         st.error(f"Model file not found at `{model_path}`. Save your trained model first.")
#     else:
#         model = load_model(model_path)

#         input_df = pd.DataFrame([{
#             "Follower_Count": follower_count,
#             "Platform": platform,
#             "Hashtag_Count": hashtag_count,
#             "Content_Length": content_length,
#             "Content_Type": content_type,
#             "Has_Media": "Yes" if has_media_bool else "No",
#             "Hour_of_Day": hour_of_day,
#             "Day_of_Week": day_of_week,
#             "Category": category,
#             "Influencer_Tier": derive_influencer_tier(follower_count),
#             "Sentiment": sentiment,
#             "Is_Verified": "Yes" if is_verified_bool else "No",
#         }])

#         prediction = str(model.predict(input_df)[0])

#         st.divider()
#         res_col1, res_col2 = st.columns([1.2, 1.8])

#         with res_col1:
#             st.subheader("Prediction Result")
#             badge_style = {
#                 "High": ("🟢 HIGH ENGAGEMENT", st.success),
#                 "Medium": ("🟡 MEDIUM ENGAGEMENT", st.warning),
#                 "Low": ("🔴 LOW ENGAGEMENT", st.error),
#             }
#             label_text, alert_fn = badge_style.get(prediction, (f"📊 {prediction.upper()}", st.info))
#             alert_fn(f"### {label_text}\n**Model:** {model_choice}")

#         with res_col2:
#             if hasattr(model, "predict_proba"):
#                 st.subheader("Class Confidence")
#                 probs = model.predict_proba(input_df)[0]
#                 classes = [str(c) for c in model.classes_]
#                 prob_df = pd.DataFrame({"Engagement Tier": classes, "Probability": probs}).set_index("Engagement Tier")
#                 st.bar_chart(prob_df)

#         with st.expander("📋 View Input Summary Sent to Model"):
#             st.dataframe(input_df, use_container_width=True, hide_index=True)


import glob
import os
import joblib
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Engagement Tier Predictor",
    page_icon="📊",
    layout="wide",
)

# ---------------------------------------------------------------------------
# Color Styling
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
        .hero-banner {
            background: linear-gradient(135deg, #1d4ed8 0%, #6366f1 55%, #06b6d4 100%);
            padding: 1.4rem 1.75rem;
            border-radius: 16px;
            color: #ffffff;
            margin-bottom: 1.1rem;
            box-shadow: 0 10px 24px rgba(29, 78, 216, 0.2);
        }
        .hero-banner h1 {
            color: #ffffff !important;
            margin: 0 0 0.3rem 0;
            font-size: 1.85rem;
        }
        .hero-banner p {
            color: #ecfeff;
            margin: 0;
            font-size: 0.98rem;
        }

        .pred-high {
            background: linear-gradient(135deg, #064e3b 0%, #047857 100%);
            border: 1px solid #34d399;
            border-radius: 14px;
            padding: 1.2rem;
            color: #ecfdf5;
        }
        .pred-medium {
            background: linear-gradient(135deg, #78350f 0%, #b45309 100%);
            border: 1px solid #fbbf24;
            border-radius: 14px;
            padding: 1.2rem;
            color: #fffbeb;
        }
        .pred-low {
            background: linear-gradient(135deg, #7f1d1d 0%, #b91c1c 100%);
            border: 1px solid #f87171;
            border-radius: 14px;
            padding: 1.2rem;
            color: #fef2f2;
        }
        .pred-other {
            background: linear-gradient(135deg, #1e3a8a 0%, #1d4ed8 100%);
            border: 1px solid #60a5fa;
            border-radius: 14px;
            padding: 1.2rem;
            color: #eff6ff;
        }

        div.stButton > button[kind="primary"] {
            background: linear-gradient(90deg, #4f46e5 0%, #0891b2 100%);
            color: #ffffff;
            border: none;
            border-radius: 10px;
            font-weight: 700;
            padding: 0.6rem 1.2rem;
        }
        div.stButton > button[kind="primary"]:hover {
            filter: brightness(1.08);
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# 1. Model Registry
# ---------------------------------------------------------------------------
FRIENDLY_NAMES = {
    "best_model.joblib": "Best Pipeline (models/best_model.joblib)",
    "decision_tree_pipeline.joblib": "Decision Tree (Sokeng)",
    "kanika_knn_pipeline.joblib": "K-Nearest Neighbors (Kanika)",
    "gaussian_nb_pipeline.joblib": "Gaussian Naive Bayes (Anna)",
}


def get_model_registry() -> dict[str, str]:
    registry: dict[str, str] = {}
    seen_paths: set[str] = set()

    for folder in ("models", "Results"):
        for file_path in sorted(glob.glob(os.path.join(folder, "*.joblib"))):
            norm_path = os.path.normcase(os.path.abspath(file_path))
            if norm_path in seen_paths:
                continue
            seen_paths.add(norm_path)
            filename = os.path.basename(file_path)
            label = FRIENDLY_NAMES.get(filename, filename)
            registry[label] = file_path

    if not registry:
        return {
            "Decision Tree (Sokeng)": os.path.join("Results", "decision_tree_pipeline.joblib"),
            "K-Nearest Neighbors (Kanika)": os.path.join("Results", "kanika_knn_pipeline.joblib"),
            "Gaussian Naive Bayes (Anna)": os.path.join("Results", "gaussian_nb_pipeline.joblib"),
        }
    return registry


MODEL_REGISTRY = get_model_registry()


@st.cache_resource
def load_model(path: str):
    return joblib.load(path)


def derive_influencer_tier(followers: int) -> str:
    if followers < 1000:
        return "Nano-tier"
    elif followers < 10000:
        return "Micro-tier"
    elif followers < 100000:
        return "Mid-tier"
    elif followers < 1000000:
        return "Macro-tier"
    return "Mega-tier"


def predict_with_fallback(model, base_row: dict):
    """Try string Yes/No first; if pipeline/model expects 1/0 or bool, fall back cleanly."""
    df_str = pd.DataFrame([{
        **base_row,
        "Has_Media": "Yes" if base_row["has_media_bool"] else "No",
        "Is_Verified": "Yes" if base_row["is_verified_bool"] else "No",
    }]).drop(columns=["has_media_bool", "is_verified_bool"])

    try:
        return model.predict(df_str)[0], df_str
    except ValueError:
        df_num = pd.DataFrame([{
            **base_row,
            "Has_Media": int(base_row["has_media_bool"]),
            "Is_Verified": int(base_row["is_verified_bool"]),
        }]).drop(columns=["has_media_bool", "is_verified_bool"])
        return model.predict(df_num)[0], df_num


# ---------------------------------------------------------------------------
# 2. Quick-Fill Presets for Easy Testing & Live Demos
# ---------------------------------------------------------------------------
PRESETS = {
    "Viral Creator Post": {
        "follower_count": 250000,
        "platform": "TikTok",
        "is_verified": True,
        "content_type": "Video",
        "category": "Entertainment",
        "content_length": 180,
        "hashtag_count": 5,
        "has_media": True,
        "sentiment": "Positive",
        "day_of_week": "Friday",
        "hour_of_day": 20,
    },
    "Average Mid-Size Post": {
        "follower_count": 25000,
        "platform": "Instagram",
        "is_verified": False,
        "content_type": "Carousel",
        "category": "Lifestyle",
        "content_length": 120,
        "hashtag_count": 4,
        "has_media": True,
        "sentiment": "Neutral",
        "day_of_week": "Wednesday",
        "hour_of_day": 14,
    },
    "New Small Account": {
        "follower_count": 450,
        "platform": "Facebook",
        "is_verified": False,
        "content_type": "Text",
        "category": "Tech",
        "content_length": 45,
        "hashtag_count": 1,
        "has_media": False,
        "sentiment": "Negative",
        "day_of_week": "Tuesday",
        "hour_of_day": 4,
    },
}

if "form_state" not in st.session_state:
    st.session_state.form_state = PRESETS["Average Mid-Size Post"].copy()


def apply_preset(preset_name: str):
    st.session_state.form_state = PRESETS[preset_name].copy()


# ---------------------------------------------------------------------------
# 3. Sidebar: Model Selection & Guide
# ---------------------------------------------------------------------------
with st.sidebar:
    st.header("⚙️ Model Settings")
    model_choice = st.selectbox("Select ML Model", list(MODEL_REGISTRY.keys()))
    model_path = MODEL_REGISTRY[model_choice]

    if os.path.exists(model_path):
        st.success(f"Loaded: `{model_path}`")
    else:
        st.warning(f"Missing file: `{model_path}`")

    st.divider()
    st.markdown(
        "**How it works**\n"
        "1. Pick a **Quick Preset** or customize the 3 tabs.\n"
        "2. Click **Predict Engagement Tier**.\n"
        "3. View the predicted tier (`Low`, `Medium`, `High`) and confidence breakdown."
    )

# ---------------------------------------------------------------------------
# 4. Header & Quick Preset Buttons
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div class="hero-banner">
        <h1>📊 Social Media Engagement Tier Predictor</h1>
        <p>Configure creator and post attributes below—or load a sample scenario in one click.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("**Quick Fill Sample Scenarios:**")
p_col1, p_col2, p_col3, _ = st.columns([1.2, 1.3, 1.2, 2.3])
with p_col1:
    st.button("🔥 Viral Creator Post", on_click=apply_preset, args=("Viral Creator Post",), use_container_width=True)
with p_col2:
    st.button("⚖️ Average Mid-Size Post", on_click=apply_preset, args=("Average Mid-Size Post",), use_container_width=True)
with p_col3:
    st.button("🌱 New Small Account", on_click=apply_preset, args=("New Small Account",), use_container_width=True)

st.divider()

# ---------------------------------------------------------------------------
# 5. Organized Input Tabs
# ---------------------------------------------------------------------------
state = st.session_state.form_state

PLATFORMS = ["TikTok", "Instagram", "Facebook", "YouTube", "Twitter"]
CONTENT_TYPES = ["Video", "Image", "Carousel", "Text", "Reel", "Story"]
CATEGORIES = ["Travel", "Tech", "Lifestyle", "Food", "Fashion", "Education", "Entertainment"]
SENTIMENTS = ["Positive", "Neutral", "Negative"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

tab_creator, tab_content, tab_timing = st.tabs([
    "👤 1. Creator Profile",
    "📝 2. Post Content",
    "⏰ 3. Timing & Context",
])

with tab_creator:
    c1, c2 = st.columns(2)
    with c1:
        follower_count = st.number_input(
            "Follower Count",
            min_value=0,
            value=int(state["follower_count"]),
            step=500,
            help="Total followers on the selected platform.",
        )
        platform = st.selectbox(
            "Platform",
            PLATFORMS,
            index=PLATFORMS.index(state["platform"]),
        )
    with c2:
        is_verified_bool = st.toggle(
            "Verified Account",
            value=bool(state["is_verified"]),
        )

with tab_content:
    c1, c2 = st.columns(2)
    with c1:
        content_type = st.selectbox(
            "Content Type",
            CONTENT_TYPES,
            index=CONTENT_TYPES.index(state["content_type"]),
        )
        category = st.selectbox(
            "Content Category",
            CATEGORIES,
            index=CATEGORIES.index(state["category"]),
        )
        has_media_bool = st.toggle(
            "Includes Media (Image / Video)",
            value=bool(state["has_media"]),
        )
    with c2:
        content_length = st.slider(
            "Caption / Content Length (characters)",
            min_value=1,
            max_value=1000,
            value=int(state["content_length"]),
        )
        hashtag_count = st.slider(
            "Hashtag Count",
            min_value=0,
            max_value=30,
            value=int(state["hashtag_count"]),
        )

with tab_timing:
    c1, c2 = st.columns(2)
    with c1:
        day_of_week = st.selectbox(
            "Day of Week",
            DAYS,
            index=DAYS.index(state["day_of_week"]),
        )
        hour_of_day = st.slider(
            "Posting Hour (24-hour format)",
            min_value=0,
            max_value=23,
            value=int(state["hour_of_day"]),
        )
    with c2:
        sentiment = st.radio(
            "Post Sentiment",
            SENTIMENTS,
            index=SENTIMENTS.index(state["sentiment"]),
            horizontal=True,
        )

st.session_state.form_state = {
    "follower_count": follower_count,
    "platform": platform,
    "is_verified": is_verified_bool,
    "content_type": content_type,
    "category": category,
    "content_length": content_length,
    "hashtag_count": hashtag_count,
    "has_media": has_media_bool,
    "sentiment": sentiment,
    "day_of_week": day_of_week,
    "hour_of_day": hour_of_day,
}

st.write("")
predict_clicked = st.button("🚀 Predict Engagement Tier", type="primary", use_container_width=True)

# ---------------------------------------------------------------------------
# 6. Prediction & Visual Result Display
# ---------------------------------------------------------------------------
if predict_clicked:
    if not os.path.exists(model_path):
        st.error(f"Model file not found at `{model_path}`. Save your trained model first.")
    else:
        model = load_model(model_path)

        base_row = {
            "Follower_Count": follower_count,
            "Platform": platform,
            "Hashtag_Count": hashtag_count,
            "Content_Length": content_length,
            "Content_Type": content_type,
            "has_media_bool": has_media_bool,
            "Hour_of_Day": hour_of_day,
            "Day_of_Week": day_of_week,
            "Category": category,
            "Influencer_Tier": derive_influencer_tier(follower_count),
            "Sentiment": sentiment,
            "is_verified_bool": is_verified_bool,
        }

        try:
            raw_pred, input_df = predict_with_fallback(model, base_row)
            prediction = str(raw_pred)

            st.divider()
            res_col1, res_col2 = st.columns([1.2, 1.8])

            with res_col1:
                st.subheader("Prediction Result")
                card_style = {
                    "High": ("🟢 HIGH ENGAGEMENT", "pred-high"),
                    "Medium": ("🟡 MEDIUM ENGAGEMENT", "pred-medium"),
                    "Low": ("🔴 LOW ENGAGEMENT", "pred-low"),
                }
                label_text, card_cls = card_style.get(prediction, (f"📊 {prediction.upper()}", "pred-other"))
                st.markdown(
                    f"""
                    <div class="{card_cls}">
                        <div style="font-size: 1.35rem; font-weight: 800; margin-bottom: 0.35rem;">{label_text}</div>
                        <div style="font-size: 0.95rem;"><strong>Model:</strong> {model_choice}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            with res_col2:
                if hasattr(model, "predict_proba"):
                    st.subheader("Class Confidence")
                    probs = model.predict_proba(input_df)[0]
                    classes = [str(c) for c in model.classes_]
                    prob_df = pd.DataFrame({"Engagement Tier": classes, "Probability": probs}).set_index("Engagement Tier")
                    st.bar_chart(prob_df, color="#38bdf8")

            with st.expander("📋 View Input Summary Sent to Model"):
                st.dataframe(input_df, use_container_width=True, hide_index=True)

        except Exception as e:
            st.error(f"Prediction error: {e}")