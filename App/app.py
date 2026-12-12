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
# 1. Model Registry
# ---------------------------------------------------------------------------

MODEL_REGISTRY = {
    "Decision Tree (Sokeng)": os.path.join("Results", "decision_tree_pipeline.joblib"),
    "K-Nearest Neighbors (Kanika)": os.path.join("Results", "kanika_knn_pipeline.joblib"),
    "Gaussian Naive Bayes(Anna)": os.path.join("Results", "gaussian_nb_pipeline.joblib"),
}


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
st.title("📊 Social Media Engagement Tier Predictor")
st.caption("Configure creator and post attributes below—or load a sample scenario in one click.")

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

        input_df = pd.DataFrame([{
            "Follower_Count": follower_count,
            "Platform": platform,
            "Hashtag_Count": hashtag_count,
            "Content_Length": content_length,
            "Content_Type": content_type,
            "Has_Media": "Yes" if has_media_bool else "No",
            "Hour_of_Day": hour_of_day,
            "Day_of_Week": day_of_week,
            "Category": category,
            "Influencer_Tier": derive_influencer_tier(follower_count),
            "Sentiment": sentiment,
            "Is_Verified": "Yes" if is_verified_bool else "No",
        }])

        prediction = str(model.predict(input_df)[0])

        st.divider()
        res_col1, res_col2 = st.columns([1.2, 1.8])

        with res_col1:
            st.subheader("Prediction Result")
            badge_style = {
                "High": ("🟢 HIGH ENGAGEMENT", st.success),
                "Medium": ("🟡 MEDIUM ENGAGEMENT", st.warning),
                "Low": ("🔴 LOW ENGAGEMENT", st.error),
            }
            label_text, alert_fn = badge_style.get(prediction, (f"📊 {prediction.upper()}", st.info))
            alert_fn(f"### {label_text}\n**Model:** {model_choice}")

        with res_col2:
            if hasattr(model, "predict_proba"):
                st.subheader("Class Confidence")
                probs = model.predict_proba(input_df)[0]
                classes = [str(c) for c in model.classes_]
                prob_df = pd.DataFrame({"Engagement Tier": classes, "Probability": probs}).set_index("Engagement Tier")
                st.bar_chart(prob_df)

        with st.expander("📋 View Input Summary Sent to Model"):
            st.dataframe(input_df, use_container_width=True, hide_index=True)