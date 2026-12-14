

# import os
# import joblib
# import pandas as pd
# import streamlit as st

# # ==========================================
# # 1. PAGE CONFIGURATION
# # ==========================================

# st.set_page_config(
#     page_title="MEATEKA | Engagement Predictor",
#     page_icon=None,
#     layout="wide",
#     initial_sidebar_state="expanded",
# )


# # ==========================================
# # 2. CUSTOM CSS - CLEAN LIGHT, NAVY & GRAY THEME
# # ==========================================

# st.markdown(
#     """
# <style>
# /* Force light app background and crisp dark text */
# .stApp,
# [data-testid="stAppViewContainer"],
# [data-testid="stHeader"] {
#     background-color: #F4F7FC !important;
#     color: #132238 !important;
# }

# .block-container {
#     padding-top: 2rem;
#     padding-bottom: 2.5rem;
# }

# /* Sidebar */
# section[data-testid="stSidebar"] {
#     background-color: #0F1E3A !important;
# }

# section[data-testid="stSidebar"] * {
#     color: #F1F5F9 !important;
# }

# section[data-testid="stSidebar"] div[role="radiogroup"] label {
#     background-color: rgba(255, 255, 255, 0.04);
#     border-radius: 8px;
#     padding: 8px 12px;
#     margin-bottom: 4px;
# }

# section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
#     background-color: rgba(57, 121, 201, 0.35);
# }

# /* Headings & Body Text */
# h1, .stMarkdown h1 {
#     color: #0F1E3A !important;
#     font-weight: 800 !important;
# }

# h2, h3, h4, .stMarkdown h2, .stMarkdown h3, .stMarkdown h4 {
#     color: #1B3B6F !important;
#     font-weight: 700 !important;
# }

# p, label, .stMarkdown p, .stCaption {
#     color: #334155 !important;
# }

# /* Form & Widget Labels */
# .stSelectbox label,
# .stNumberInput label,
# .stSlider label,
# .stFileUploader label {
#     color: #132238 !important;
#     font-weight: 600 !important;
# }

# /* Metric Cards */
# div[data-testid="stMetric"] {
#     background-color: #FFFFFF !important;
#     padding: 18px 20px;
#     border-radius: 14px;
#     border: 1px solid #DCE6F5;
#     box-shadow: 0 4px 12px rgba(15, 30, 58, 0.05);
# }

# div[data-testid="stMetric"] label {
#     color: #475569 !important;
# }

# div[data-testid="stMetric"] [data-testid="stMetricValue"] {
#     color: #0F1E3A !important;
#     font-weight: 800;
# }

# /* Metric delta badge in gray */
# div[data-testid="stMetricDelta"],
# div[data-testid="stMetricDelta"] > div,
# div[data-testid="stMetricDelta"] span,
# div[data-testid="stMetricDelta"] svg {
#     background-color: #E2E8F0 !important;
#     color: #334155 !important;
#     fill: #334155 !important;
#     border-radius: 999px !important;
# }

# div[data-testid="stMetricDelta"] {
#     padding: 2px 10px !important;
#     width: fit-content !important;
# }

# /* Buttons */
# .stButton > button,
# .stFormSubmitButton > button {
#     background-color: #2563EB !important;
#     color: #FFFFFF !important;
#     border: none !important;
#     border-radius: 10px !important;
#     font-weight: 700 !important;
#     min-height: 46px;
#     transition: all 0.25s ease;
# }

# .stButton > button *,
# .stFormSubmitButton > button * {
#     color: #FFFFFF !important;
# }

# .stButton > button:hover,
# .stFormSubmitButton > button:hover {
#     background-color: #1E40AF !important;
#     color: #FFFFFF !important;
# }

# /* Uniform Input Fields */
# div[data-baseweb="select"] > div,
# div[data-baseweb="input"] > div,
# div[data-baseweb="input"] input {
#     background-color: #F8FAFC !important;
#     color: #1E293B !important;
#     border-radius: 9px !important;
#     border: 1px solid #CBD5E1 !important;
#     min-height: 44px !important;
# }

# div[data-baseweb="select"] span,
# div[data-baseweb="select"] svg {
#     color: #1E293B !important;
#     fill: #1E293B !important;
# }

# div[data-baseweb="popover"] div,
# div[data-baseweb="menu"] li {
#     background-color: #FFFFFF !important;
#     color: #1E293B !important;
# }

# /* Matching status box for Model & Quick Preset row */
# .preset-status-box {
#     background-color: #F1F5F9;
#     color: #1E293B !important;
#     border: 1px solid #CBD5E1;
#     border-radius: 9px;
#     min-height: 44px;
#     padding: 0 14px;
#     display: flex;
#     align-items: center;
#     font-weight: 600;
#     font-size: 14px;
# }

# /* Result Card */
# .result-card {
#     background: linear-gradient(125deg, #0F1E3A 0%, #2563EB 100%);
#     padding: 32px;
#     border-radius: 18px;
#     text-align: center;
#     margin-top: 12px;
#     margin-bottom: 20px;
#     box-shadow: 0 10px 25px rgba(15, 30, 58, 0.15);
# }

# .result-card h1 {
#     color: #FFFFFF !important;
#     font-size: 40px !important;
#     margin: 10px 0 !important;
# }

# .result-card p {
#     color: #E2E8F0 !important;
#     font-size: 15px;
#     margin: 4px 0;
# }

# .high-result {
#     color: #4ADE80 !important;
# }

# .medium-result {
#     color: #FACC15 !important;
# }

# .low-result {
#     color: #FCA5A5 !important;
# }

# .subtitle {
#     color: #475569 !important;
#     font-size: 16px;
# }

# .tip-box {
#     background-color: #FFFFFF;
#     border-left: 4px solid #64748B;
#     border-radius: 10px;
#     padding: 16px 20px;
#     border-top: 1px solid #E2E8F0;
#     border-right: 1px solid #E2E8F0;
#     border-bottom: 1px solid #E2E8F0;
# }

# hr {
#     border-color: #DCE6F5;
# }

# div[data-testid="stExpander"] {
#     background-color: #FFFFFF !important;
#     border: 1px solid #DCE6F5;
#     border-radius: 12px;
# }

# div[data-testid="stProgressBar"] > div > div {
#     background-color: #2563EB;
# }
# </style>
# """,
#     unsafe_allow_html=True,
# )


# # ==========================================
# # 3. HELPER FUNCTIONS & MODEL CONFIG
# # ==========================================

# MODELS = {
#     "Decision Tree": "Results/decision_tree_pipeline.joblib",
#     "K-Nearest Neighbors": "Results/kanika_knn_pipeline.joblib",
#     "Gaussian Naive Bayes": "Results/gaussian_nb_model.joblib",
#     "Random Forest": "Results/random_forest_pipeline.joblib",
#     "Logistic Regression": "Results/logistic_regression.joblib",
# }

# PRESETS = {
#     "Custom": None,
#     "High-Reach Reel": {
#         "follower_count": 85000,
#         "platform": "TikTok",
#         "is_verified": True,
#         "content_type": "Reel",
#         "category": "Entertainment",
#         "sentiment": "Positive",
#         "content_length": 110,
#         "hashtag_count": 5,
#         "has_media": True,
#         "day_of_week": "Friday",
#         "hour_of_day": 19,
#     },
#     "Educational Carousel": {
#         "follower_count": 18000,
#         "platform": "Instagram",
#         "is_verified": False,
#         "content_type": "Carousel",
#         "category": "Education",
#         "sentiment": "Positive",
#         "content_length": 240,
#         "hashtag_count": 6,
#         "has_media": True,
#         "day_of_week": "Wednesday",
#         "hour_of_day": 12,
#     },
#     "Quick Text Update": {
#         "follower_count": 1200,
#         "platform": "Facebook",
#         "is_verified": False,
#         "content_type": "Text",
#         "category": "Lifestyle",
#         "sentiment": "Neutral",
#         "content_length": 60,
#         "hashtag_count": 1,
#         "has_media": False,
#         "day_of_week": "Monday",
#         "hour_of_day": 3,
#     },
# }


# def get_influencer_tier(followers: int) -> str:
#     if followers < 1000:
#         return "Nano-tier"
#     elif followers < 10000:
#         return "Micro-tier"
#     elif followers < 100000:
#         return "Mid-tier"
#     elif followers < 1000000:
#         return "Macro-tier"
#     return "Mega-tier"


# @st.cache_resource
# def load_model(path: str):
#     return joblib.load(path)


# def prepare_model_df(
#     follower_count,
#     platform,
#     hashtag_count,
#     content_length,
#     content_type,
#     has_media,
#     hour_of_day,
#     day_of_week,
#     category,
#     sentiment,
#     is_verified,
# ) -> pd.DataFrame:
#     return pd.DataFrame(
#         [
#             {
#                 "Follower_Count": follower_count,
#                 "Platform": platform,
#                 "Hashtag_Count": hashtag_count,
#                 "Content_Length": content_length,
#                 "Content_Type": content_type,
#                 "Has_Media": has_media,
#                 "Hour_of_Day": hour_of_day,
#                 "Day_of_Week": day_of_week,
#                 "Category": category,
#                 "Influencer_Tier": get_influencer_tier(int(follower_count)),
#                 "Sentiment": sentiment,
#                 "Is_Verified": is_verified,
#             }
#         ]
#     )


# def get_optimization_tips(prediction, has_media, hashtag_count, hour_of_day, content_type):
#     tips = []
#     if not has_media:
#         tips.append("Add visual media (image, video, or reel) to boost scroll-stopping power.")
#     if hashtag_count < 3:
#         tips.append("Consider using 3-6 relevant hashtags to improve discoverability.")
#     elif hashtag_count > 10:
#         tips.append("Too many hashtags can look spammy; try narrowing down to the most relevant ones.")
#     if hour_of_day < 7 or hour_of_day > 22:
#         tips.append("Posting late at night or early morning may reach fewer active users.")
#     if content_type == "Text" and prediction != "High":
#         tips.append("Testing a Carousel or Reel format on the same topic often lifts engagement.")
#     if not tips:
#         tips.append("Your posting setup looks well-balanced; keep your hook strong in the first 3 seconds.")
#     return tips


# # ==========================================
# # 4. SIDEBAR (NO LEADING SPACES IN HTML)
# # ==========================================

# st.sidebar.markdown(
#     """<div style="padding: 12px 4px;">
# <div style="color: #FFFFFF; font-size: 30px; font-weight: 800; line-height: 1.1;">MEATEKA</div>
# <div style="color: #93C5FD; font-size: 12px; letter-spacing: 1px; margin-top: 4px;">SOCIAL MEDIA INTELLIGENCE</div>
# </div>""",
#     unsafe_allow_html=True,
# )

# st.sidebar.markdown("---")

# page = st.sidebar.radio("NAVIGATION", ["Dashboard", "About Models"])

# st.sidebar.markdown("---")

# st.sidebar.markdown(
#     """<div style="background-color: #1B3B6F; padding: 14px; border-radius: 12px;">
# <div style="color: #FFFFFF; font-weight: 700; margin-bottom: 4px;">Welcome to MEATEKA!</div>
# <div style="color: #DBEAFE; font-size: 12px; line-height: 1.4;">Make smarter content decisions with machine learning.</div>
# </div>""",
#     unsafe_allow_html=True,
# )

# st.sidebar.markdown("<br>", unsafe_allow_html=True)
# st.sidebar.caption("MEATEKA © 2026")


# # ==========================================
# # 5. DASHBOARD PAGE
# # ==========================================

# if page == "Dashboard":
#     st.title("MEATEKA Dashboard")
#     st.markdown(
#         '<p class="subtitle">Know What to Create. Where to Post. When to Post.<br>'
#         "Predict social media engagement using Machine Learning.</p>",
#         unsafe_allow_html=True,
#     )
#     st.markdown("---")

#     # TOP METRICS
#     st.subheader("Your Prediction Workspace")
#     col1, col2, col3, col4 = st.columns(4)
#     col1.metric("Available Models", "5", "ML Algorithms")
#     col2.metric("Supported Platforms", "3", "TikTok / IG / FB")
#     col3.metric("Engagement Classes", "3", "Low / Medium / High")
#     col4.metric("Post Features", "11", "Creator & Content")

#     st.markdown("---")

#     # MODEL & PRESET SELECTION (SAME SIZE & SAME COLOR)
#     st.subheader("Select Model & Quick Preset")
#     col1, col2, col3 = st.columns(3)

#     with col1:
#         model_name = st.selectbox("Choose Machine Learning Algorithm", list(MODELS.keys()))

#     with col2:
#         preset_name = st.selectbox("Load Sample Scenario", list(PRESETS.keys()))

#     with col3:
#         st.markdown(
#             '<label style="display:block; margin-bottom:0.5rem; color:#132238; font-weight:600;">Model Status</label>',
#             unsafe_allow_html=True,
#         )
#         model_path = MODELS[model_name]
#         status_text = (
#             f"Ready: {model_name}" if os.path.exists(model_path) else f"Missing: {model_name}"
#         )
#         st.markdown(
#             f'<div class="preset-status-box">{status_text}</div>',
#             unsafe_allow_html=True,
#         )

#     preset = PRESETS[preset_name] or {}

#     st.markdown("---")

#     # ======================================
#     # INPUT FORM
#     # ======================================
#     st.subheader("Post Information")

#     with st.form("prediction_form"):
#         st.markdown("### Creator Information")
#         col1, col2, col3 = st.columns(3)

#         with col1:
#             follower_count = st.number_input(
#                 "Follower Count",
#                 min_value=0,
#                 value=preset.get("follower_count", 25000),
#                 step=500,
#             )

#         with col2:
#             platforms = ["TikTok", "Instagram", "Facebook"]
#             platform = st.selectbox(
#                 "Platform",
#                 platforms,
#                 index=platforms.index(preset["platform"]) if "platform" in preset else 0,
#             )

#         with col3:
#             is_verified = st.selectbox(
#                 "Verified Account",
#                 [False, True],
#                 index=1 if preset.get("is_verified", False) else 0,
#                 format_func=lambda x: "Yes" if x else "No",
#             )

#         st.markdown("---")
#         st.markdown("### Post Information")
#         col1, col2, col3 = st.columns(3)

#         with col1:
#             content_types = ["Video", "Image", "Carousel", "Text", "Reel", "Story"]
#             content_type = st.selectbox(
#                 "Content Type",
#                 content_types,
#                 index=content_types.index(preset["content_type"])
#                 if "content_type" in preset
#                 else 0,
#             )

#         with col2:
#             categories = [
#                 "Travel",
#                 "Tech",
#                 "Lifestyle",
#                 "Food",
#                 "Fashion",
#                 "Education",
#                 "Entertainment",
#             ]
#             category = st.selectbox(
#                 "Category",
#                 categories,
#                 index=categories.index(preset["category"]) if "category" in preset else 0,
#             )

#         with col3:
#             sentiments = ["Positive", "Neutral", "Negative"]
#             sentiment = st.selectbox(
#                 "Sentiment",
#                 sentiments,
#                 index=sentiments.index(preset["sentiment"]) if "sentiment" in preset else 0,
#             )

#         col1, col2, col3 = st.columns(3)

#         with col1:
#             content_length = st.number_input(
#                 "Content Length (characters)",
#                 min_value=1,
#                 max_value=1000,
#                 value=preset.get("content_length", 120),
#             )

#         with col2:
#             hashtag_count = st.number_input(
#                 "Hashtag Count",
#                 min_value=0,
#                 max_value=30,
#                 value=preset.get("hashtag_count", 4),
#             )

#         with col3:
#             has_media = st.selectbox(
#                 "Has Media",
#                 [True, False],
#                 index=0 if preset.get("has_media", True) else 1,
#                 format_func=lambda x: "Yes" if x else "No",
#             )

#         st.markdown("---")
#         st.markdown("### Posting Time")
#         col1, col2 = st.columns(2)

#         with col1:
#             days = [
#                 "Monday",
#                 "Tuesday",
#                 "Wednesday",
#                 "Thursday",
#                 "Friday",
#                 "Saturday",
#                 "Sunday",
#             ]
#             day_of_week = st.selectbox(
#                 "Day of Week",
#                 days,
#                 index=days.index(preset["day_of_week"]) if "day_of_week" in preset else 0,
#             )

#         with col2:
#             hour_of_day = st.slider(
#                 "Hour of Day",
#                 min_value=0,
#                 max_value=23,
#                 value=preset.get("hour_of_day", 14),
#                 format="%d:00",
#             )

#         st.markdown("---")
#         predict_button = st.form_submit_button(
#             "Predict Engagement Level", use_container_width=True
#         )

#     # ======================================
#     # PREDICTION PROCESS
#     # ======================================
#     if predict_button:
#         if not os.path.exists(model_path):
#             st.error("Model file not found! Please check your Results folder.")
#         else:
#             try:
#                 model = load_model(model_path)
#                 model_input = prepare_model_df(
#                     follower_count=follower_count,
#                     platform=platform,
#                     hashtag_count=hashtag_count,
#                     content_length=content_length,
#                     content_type=content_type,
#                     has_media=has_media,
#                     hour_of_day=hour_of_day,
#                     day_of_week=day_of_week,
#                     category=category,
#                     sentiment=sentiment,
#                     is_verified=is_verified,
#                 )

#                 prediction = model.predict(model_input)[0]

#                 st.markdown("---")
#                 st.subheader("Prediction Results")

#                 if prediction == "High":
#                     result_class = "high-result"
#                 elif prediction == "Medium":
#                     result_class = "medium-result"
#                 else:
#                     result_class = "low-result"

#                 st.markdown(
#                     f"""<div class="result-card">
# <p>YOUR PREDICTED ENGAGEMENT LEVEL</p>
# <h1 class="{result_class}">{prediction}</h1>
# <p>Model: <strong>{model_name}</strong> | Platform: <strong>{platform}</strong></p>
# </div>""",
#                     unsafe_allow_html=True,
#                 )

#                 # ACTIONABLE TIPS
#                 tips = get_optimization_tips(
#                     prediction, has_media, hashtag_count, hour_of_day, content_type
#                 )
#                 st.markdown("#### Content Suggestions")
#                 tips_html = "<br>".join(f"- {t}" for t in tips)
#                 st.markdown(f'<div class="tip-box">{tips_html}</div>', unsafe_allow_html=True)

#                 st.markdown("<br>", unsafe_allow_html=True)

#                 # PROBABILITY BREAKDOWN
#                 if hasattr(model, "predict_proba"):
#                     probabilities = model.predict_proba(model_input)[0]
#                     results = pd.DataFrame(
#                         {
#                             "Engagement Level": model.classes_,
#                             "Probability": probabilities * 100,
#                         }
#                     ).sort_values(by="Probability", ascending=False)

#                     st.subheader("Prediction Probabilities")
#                     col1, col2 = st.columns([1.5, 1])

#                     with col1:
#                         st.markdown("#### Probability Distribution")
#                         st.bar_chart(
#                             results.set_index("Engagement Level"),
#                             horizontal=True,
#                             x_label="Probability (%)",
#                         )

#                     with col2:
#                         st.markdown("#### Confidence Scores")
#                         for _, row in results.iterrows():
#                             st.write(f"**{row['Engagement Level']}**")
#                             st.progress(float(row["Probability"]) / 100)
#                             st.caption(f"{row['Probability']:.2f}%")

#             except Exception as e:
#                 st.error(f"Prediction Error: {str(e)}")


# # ==========================================
# # 6. ABOUT MODELS PAGE
# # ==========================================

# elif page == "About Models":
#     st.title("About Machine Learning Models")
#     st.markdown(
#         '<p class="subtitle">MEATEKA uses five Machine Learning algorithms '
#         "to predict social media engagement.</p>",
#         unsafe_allow_html=True,
#     )
#     st.markdown("---")

#     model_descriptions = {
#         "Decision Tree": "Uses a tree-like structure to make predictions by following decision rules.",
#         "K-Nearest Neighbors": "Predicts engagement by comparing new data with similar existing data points.",
#         "Gaussian Naive Bayes": "Uses probability and statistical assumptions to classify engagement levels.",
#         "Random Forest": "Combines multiple decision trees to improve prediction performance.",
#         "Logistic Regression": "Uses statistical methods to calculate the probability of different engagement classes.",
#     }

#     for name, description in model_descriptions.items():
#         with st.expander(name):
#             st.write(description)
#             if os.path.exists(MODELS[name]):
#                 st.success("Model file found.")
#             else:
#                 st.warning("Model file not found.")

#     st.markdown("---")
#     st.subheader("Engagement Categories")

#     col1, col2, col3 = st.columns(3)

#     with col1:
#         st.markdown(
#             """<div style="background-color: #FCEAEA; padding: 20px; border-radius: 12px; text-align: center;">
# <h2 style="color: #D94F4F !important; margin-bottom: 6px;">LOW</h2>
# <p style="color: #7F1D1D !important; margin: 0;">Low predicted engagement</p>
# </div>""",
#             unsafe_allow_html=True,
#         )

#     with col2:
#         st.markdown(
#             """<div style="background-color: #FFF4DF; padding: 20px; border-radius: 12px; text-align: center;">
# <h2 style="color: #C27803 !important; margin-bottom: 6px;">MEDIUM</h2>
# <p style="color: #78350F !important; margin: 0;">Medium predicted engagement</p>
# </div>""",
#             unsafe_allow_html=True,
#         )

#     with col3:
#         st.markdown(
#             """<div style="background-color: #E3F5EE; padding: 20px; border-radius: 12px; text-align: center;">
# <h2 style="color: #15803D !important; margin-bottom: 6px;">HIGH</h2>
# <p style="color: #14532D !important; margin: 0;">High predicted engagement</p>
# </div>""",
#             unsafe_allow_html=True,
#         )

#     st.markdown("---")
#     st.subheader("About MEATEKA")
#     st.write(
#         """
#         MEATEKA is a Social Media Engagement Prediction Platform designed to help content creators
#         and business owners make better content decisions using Machine Learning.

#         **Our slogan:** Know What to Create. Where to Post. When to Post.
#         """
#     )
#     st.info(
#         "MEATEKA provides predictions based on trained machine learning models. "
#         "Actual social media engagement may vary."
#     )

import os
import joblib
import pandas as pd
import streamlit as st

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="MEATEKA | Engagement Predictor",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded",
)


# ==========================================
# 2. CUSTOM CSS - CLEAN LIGHT, NAVY & GRAY THEME
# ==========================================

st.markdown(
    """
<style>
/* Force light app background and crisp dark text */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stHeader"] {
    background-color: #F4F7FC !important;
    color: #132238 !important;
}

.block-container {
    padding-top: 3.5rem !important;
    padding-bottom: 2.5rem !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #0F1E3A !important;
}

section[data-testid="stSidebar"] * {
    color: #F1F5F9 !important;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label {
    background-color: rgba(255, 255, 255, 0.04);
    border-radius: 8px;
    padding: 8px 12px;
    margin-bottom: 4px;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background-color: rgba(57, 121, 201, 0.35);
}

/* Headings & Body Text */
h1, .stMarkdown h1 {
    color: #0F1E3A !important;
    font-weight: 800 !important;
    line-height: 1.2 !important;
}

h2, h3, h4, .stMarkdown h2, .stMarkdown h3, .stMarkdown h4 {
    color: #1B3B6F !important;
    font-weight: 700 !important;
}

p, label, .stMarkdown p, .stCaption {
    color: #334155 !important;
}

/* Form & Widget Labels */
.stSelectbox label,
.stNumberInput label,
.stSlider label,
.stFileUploader label {
    color: #132238 !important;
    font-weight: 600 !important;
}

/* Metric Cards */
div[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    padding: 18px 20px;
    border-radius: 14px;
    border: 1px solid #DCE6F5;
    box-shadow: 0 4px 12px rgba(15, 30, 58, 0.05);
}

div[data-testid="stMetric"] label {
    color: #475569 !important;
}

div[data-testid="stMetric"] [data-testid="stMetricValue"] {
    color: #0F1E3A !important;
    font-weight: 800;
}

/* Metric delta badge in gray */
div[data-testid="stMetricDelta"],
div[data-testid="stMetricDelta"] > div,
div[data-testid="stMetricDelta"] span,
div[data-testid="stMetricDelta"] svg {
    background-color: #E2E8F0 !important;
    color: #334155 !important;
    fill: #334155 !important;
    border-radius: 999px !important;
}

div[data-testid="stMetricDelta"] {
    padding: 2px 10px !important;
    width: fit-content !important;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    background-color: #2563EB !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    min-height: 46px;
    transition: all 0.25s ease;
}

.stButton > button *,
.stFormSubmitButton > button * {
    color: #FFFFFF !important;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background-color: #1E40AF !important;
    color: #FFFFFF !important;
}

/* Uniform Input Fields */
div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div,
div[data-baseweb="input"] input {
    background-color: #F8FAFC !important;
    color: #1E293B !important;
    border-radius: 9px !important;
    border: 1px solid #CBD5E1 !important;
    min-height: 44px !important;
}

div[data-baseweb="select"] span,
div[data-baseweb="select"] svg {
    color: #1E293B !important;
    fill: #1E293B !important;
}

div[data-baseweb="popover"] div,
div[data-baseweb="menu"] li {
    background-color: #FFFFFF !important;
    color: #1E293B !important;
}

/* Matching status box for Model & Quick Preset row */
.preset-status-box {
    background-color: #F1F5F9;
    color: #1E293B !important;
    border: 1px solid #CBD5E1;
    border-radius: 9px;
    min-height: 44px;
    padding: 0 14px;
    display: flex;
    align-items: center;
    font-weight: 600;
    font-size: 14px;
}

/* Override Streamlit alerts/success/warning/info to clean blue/gray */
div[data-testid="stAlert"],
div[data-testid="stAlert"] > div {
    background-color: #EFF6FF !important;
    border: 1px solid #BFDBFE !important;
    color: #1E3A8A !important;
    border-radius: 10px !important;
}

div[data-testid="stAlert"] *,
div[data-testid="stAlert"] svg {
    color: #1E3A8A !important;
    fill: #1E3A8A !important;
}

/* Result Card */
.result-card {
    background: linear-gradient(125deg, #0F1E3A 0%, #2563EB 100%);
    padding: 32px;
    border-radius: 18px;
    text-align: center;
    margin-top: 12px;
    margin-bottom: 20px;
    box-shadow: 0 10px 25px rgba(15, 30, 58, 0.15);
}

.result-card h1 {
    color: #FFFFFF !important;
    font-size: 40px !important;
    margin: 10px 0 !important;
}

.result-card p {
    color: #E2E8F0 !important;
    font-size: 15px;
    margin: 4px 0;
}

.high-result {
    color: #93C5FD !important;
}

.medium-result {
    color: #FACC15 !important;
}

.low-result {
    color: #FCA5A5 !important;
}

.subtitle {
    color: #475569 !important;
    font-size: 16px;
}

.tip-box {
    background-color: #FFFFFF;
    border-left: 4px solid #64748B;
    border-radius: 10px;
    padding: 16px 20px;
    border-top: 1px solid #E2E8F0;
    border-right: 1px solid #E2E8F0;
    border-bottom: 1px solid #E2E8F0;
}

hr {
    border-color: #DCE6F5;
}

div[data-testid="stExpander"] {
    background-color: #FFFFFF !important;
    border: 1px solid #DCE6F5;
    border-radius: 12px;
}

div[data-testid="stProgressBar"] > div > div {
    background-color: #2563EB;
}
</style>
""",
    unsafe_allow_html=True,
)


# ==========================================
# 3. HELPER FUNCTIONS & MODEL CONFIG
# ==========================================

MODELS = {
    "Decision Tree": "Results/decision_tree_pipeline.joblib",
    "K-Nearest Neighbors": "Results/kanika_knn_pipeline.joblib",
    "Gaussian Naive Bayes": "Results/gaussian_nb_model.joblib",
    "Random Forest": "Results/random_forest_pipeline.joblib",
    "Logistic Regression": "Results/logistic_regression.joblib",
}

PRESETS = {
    "Custom": None,
    "High-Reach Reel": {
        "follower_count": 85000,
        "platform": "TikTok",
        "is_verified": True,
        "content_type": "Reel",
        "category": "Entertainment",
        "sentiment": "Positive",
        "content_length": 110,
        "hashtag_count": 5,
        "has_media": True,
        "day_of_week": "Friday",
        "hour_of_day": 19,
    },
    "Educational Carousel": {
        "follower_count": 18000,
        "platform": "Instagram",
        "is_verified": False,
        "content_type": "Carousel",
        "category": "Education",
        "sentiment": "Positive",
        "content_length": 240,
        "hashtag_count": 6,
        "has_media": True,
        "day_of_week": "Wednesday",
        "hour_of_day": 12,
    },
    "Quick Text Update": {
        "follower_count": 1200,
        "platform": "Facebook",
        "is_verified": False,
        "content_type": "Text",
        "category": "Lifestyle",
        "sentiment": "Neutral",
        "content_length": 60,
        "hashtag_count": 1,
        "has_media": False,
        "day_of_week": "Monday",
        "hour_of_day": 3,
    },
}


def get_influencer_tier(followers: int) -> str:
    if followers < 1000:
        return "Nano-tier"
    elif followers < 10000:
        return "Micro-tier"
    elif followers < 100000:
        return "Mid-tier"
    elif followers < 1000000:
        return "Macro-tier"
    return "Mega-tier"


@st.cache_resource
def load_model(path: str):
    return joblib.load(path)


def prepare_model_df(
    follower_count,
    platform,
    hashtag_count,
    content_length,
    content_type,
    has_media,
    hour_of_day,
    day_of_week,
    category,
    sentiment,
    is_verified,
) -> pd.DataFrame:
    return pd.DataFrame(
        [
            {
                "Follower_Count": follower_count,
                "Platform": platform,
                "Hashtag_Count": hashtag_count,
                "Content_Length": content_length,
                "Content_Type": content_type,
                "Has_Media": has_media,
                "Hour_of_Day": hour_of_day,
                "Day_of_Week": day_of_week,
                "Category": category,
                "Influencer_Tier": get_influencer_tier(int(follower_count)),
                "Sentiment": sentiment,
                "Is_Verified": is_verified,
            }
        ]
    )


def get_optimization_tips(prediction, has_media, hashtag_count, hour_of_day, content_type):
    tips = []
    if not has_media:
        tips.append("Add visual media (image, video, or reel) to boost scroll-stopping power.")
    if hashtag_count < 3:
        tips.append("Consider using 3-6 relevant hashtags to improve discoverability.")
    elif hashtag_count > 10:
        tips.append("Too many hashtags can look spammy; try narrowing down to the most relevant ones.")
    if hour_of_day < 7 or hour_of_day > 22:
        tips.append("Posting late at night or early morning may reach fewer active users.")
    if content_type == "Text" and prediction != "High":
        tips.append("Testing a Carousel or Reel format on the same topic often lifts engagement.")
    if not tips:
        tips.append("Your posting setup looks well-balanced; keep your hook strong in the first 3 seconds.")
    return tips


# ==========================================
# 4. SIDEBAR (NO LEADING SPACES IN HTML)
# ==========================================

st.sidebar.markdown(
    """<div style="padding: 12px 4px;">
<div style="color: #FFFFFF; font-size: 30px; font-weight: 800; line-height: 1.1;">MEATEKA</div>
<div style="color: #93C5FD; font-size: 12px; letter-spacing: 1px; margin-top: 4px;">SOCIAL MEDIA INTELLIGENCE</div>
</div>""",
    unsafe_allow_html=True,
)

st.sidebar.markdown("---")

page = st.sidebar.radio("NAVIGATION", ["Dashboard", "About Models"])

st.sidebar.markdown("---")

st.sidebar.markdown(
    """<div style="background-color: #1B3B6F; padding: 14px; border-radius: 12px;">
<div style="color: #FFFFFF; font-weight: 700; margin-bottom: 4px;">Welcome to MEATEKA!</div>
<div style="color: #DBEAFE; font-size: 12px; line-height: 1.4;">Make smarter content decisions with machine learning.</div>
</div>""",
    unsafe_allow_html=True,
)

st.sidebar.markdown("<br>", unsafe_allow_html=True)
st.sidebar.caption("MEATEKA © 2026")


# ==========================================
# 5. DASHBOARD PAGE
# ==========================================

if page == "Dashboard":
    st.title("MEATEKA Dashboard")
    st.markdown(
        '<p class="subtitle">Know What to Create. Where to Post. When to Post.<br>'
        "Predict social media engagement using Machine Learning.</p>",
        unsafe_allow_html=True,
    )
    st.markdown("---")

    # TOP METRICS
    st.subheader("Your Prediction Workspace")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Available Models", "5", "ML Algorithms")
    col2.metric("Supported Platforms", "3", "TikTok / IG / FB")
    col3.metric("Engagement Classes", "3", "Low / Medium / High")
    col4.metric("Post Features", "11", "Creator & Content")

    st.markdown("---")

    # MODEL & PRESET SELECTION (SAME SIZE & SAME COLOR)
    st.subheader("Select Model & Quick Preset")
    col1, col2, col3 = st.columns(3)

    with col1:
        model_name = st.selectbox("Choose Machine Learning Algorithm", list(MODELS.keys()))

    with col2:
        preset_name = st.selectbox("Load Sample Scenario", list(PRESETS.keys()))

    with col3:
        st.markdown(
            '<label style="display:block; margin-bottom:0.5rem; color:#132238; font-weight:600;">Model Status</label>',
            unsafe_allow_html=True,
        )
        model_path = MODELS[model_name]
        status_text = (
            f"Ready: {model_name}" if os.path.exists(model_path) else f"Missing: {model_name}"
        )
        st.markdown(
            f'<div class="preset-status-box">{status_text}</div>',
            unsafe_allow_html=True,
        )

    preset = PRESETS[preset_name] or {}

    st.markdown("---")

    # ======================================
    # INPUT FORM
    # ======================================
    st.subheader("Post Information")

    with st.form("prediction_form"):
        st.markdown("### Creator Information")
        col1, col2, col3 = st.columns(3)

        with col1:
            follower_count = st.number_input(
                "Follower Count",
                min_value=0,
                value=preset.get("follower_count", 25000),
                step=500,
            )

        with col2:
            platforms = ["TikTok", "Instagram", "Facebook"]
            platform = st.selectbox(
                "Platform",
                platforms,
                index=platforms.index(preset["platform"]) if "platform" in preset else 0,
            )

        with col3:
            is_verified = st.selectbox(
                "Verified Account",
                [False, True],
                index=1 if preset.get("is_verified", False) else 0,
                format_func=lambda x: "Yes" if x else "No",
            )

        st.markdown("---")
        st.markdown("### Post Information")
        col1, col2, col3 = st.columns(3)

        with col1:
            content_types = ["Video", "Image", "Carousel", "Text", "Reel", "Story"]
            content_type = st.selectbox(
                "Content Type",
                content_types,
                index=content_types.index(preset["content_type"])
                if "content_type" in preset
                else 0,
            )

        with col2:
            categories = [
                "Travel",
                "Tech",
                "Lifestyle",
                "Food",
                "Fashion",
                "Education",
                "Entertainment",
            ]
            category = st.selectbox(
                "Category",
                categories,
                index=categories.index(preset["category"]) if "category" in preset else 0,
            )

        with col3:
            sentiments = ["Positive", "Neutral", "Negative"]
            sentiment = st.selectbox(
                "Sentiment",
                sentiments,
                index=sentiments.index(preset["sentiment"]) if "sentiment" in preset else 0,
            )

        col1, col2, col3 = st.columns(3)

        with col1:
            content_length = st.number_input(
                "Content Length (characters)",
                min_value=1,
                max_value=1000,
                value=preset.get("content_length", 120),
            )

        with col2:
            hashtag_count = st.number_input(
                "Hashtag Count",
                min_value=0,
                max_value=30,
                value=preset.get("hashtag_count", 4),
            )

        with col3:
            has_media = st.selectbox(
                "Has Media",
                [True, False],
                index=0 if preset.get("has_media", True) else 1,
                format_func=lambda x: "Yes" if x else "No",
            )

        st.markdown("---")
        st.markdown("### Posting Time")
        col1, col2 = st.columns(2)

        with col1:
            days = [
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday",
                "Saturday",
                "Sunday",
            ]
            day_of_week = st.selectbox(
                "Day of Week",
                days,
                index=days.index(preset["day_of_week"]) if "day_of_week" in preset else 0,
            )

        with col2:
            hour_of_day = st.slider(
                "Hour of Day",
                min_value=0,
                max_value=23,
                value=preset.get("hour_of_day", 14),
                format="%d:00",
            )

        st.markdown("---")
        predict_button = st.form_submit_button(
            "Predict Engagement Level", use_container_width=True
        )

    # ======================================
    # PREDICTION PROCESS
    # ======================================
    if predict_button:
        if not os.path.exists(model_path):
            st.error("Model file not found! Please check your Results folder.")
        else:
            try:
                model = load_model(model_path)
                model_input = prepare_model_df(
                    follower_count=follower_count,
                    platform=platform,
                    hashtag_count=hashtag_count,
                    content_length=content_length,
                    content_type=content_type,
                    has_media=has_media,
                    hour_of_day=hour_of_day,
                    day_of_week=day_of_week,
                    category=category,
                    sentiment=sentiment,
                    is_verified=is_verified,
                )

                prediction = model.predict(model_input)[0]

                st.markdown("---")
                st.subheader("Prediction Results")

                if prediction == "High":
                    result_class = "high-result"
                elif prediction == "Medium":
                    result_class = "medium-result"
                else:
                    result_class = "low-result"

                st.markdown(
                    f"""<div class="result-card">
<p>YOUR PREDICTED ENGAGEMENT LEVEL</p>
<h1 class="{result_class}">{prediction}</h1>
<p>Model: <strong>{model_name}</strong> | Platform: <strong>{platform}</strong></p>
</div>""",
                    unsafe_allow_html=True,
                )

                # ACTIONABLE TIPS
                tips = get_optimization_tips(
                    prediction, has_media, hashtag_count, hour_of_day, content_type
                )
                st.markdown("#### Content Suggestions")
                tips_html = "<br>".join(f"- {t}" for t in tips)
                st.markdown(f'<div class="tip-box">{tips_html}</div>', unsafe_allow_html=True)

                st.markdown("<br>", unsafe_allow_html=True)

                # PROBABILITY BREAKDOWN
                if hasattr(model, "predict_proba"):
                    probabilities = model.predict_proba(model_input)[0]
                    results = pd.DataFrame(
                        {
                            "Engagement Level": model.classes_,
                            "Probability": probabilities * 100,
                        }
                    ).sort_values(by="Probability", ascending=False)

                    st.subheader("Prediction Probabilities")
                    col1, col2 = st.columns([1.5, 1])

                    with col1:
                        st.markdown("#### Probability Distribution")
                        st.bar_chart(
                            results.set_index("Engagement Level"),
                            horizontal=True,
                            x_label="Probability (%)",
                        )

                    with col2:
                        st.markdown("#### Confidence Scores")
                        for _, row in results.iterrows():
                            st.write(f"**{row['Engagement Level']}**")
                            st.progress(float(row["Probability"]) / 100)
                            st.caption(f"{row['Probability']:.2f}%")

            except Exception as e:
                st.error(f"Prediction Error: {str(e)}")


# ==========================================
# 6. ABOUT MODELS PAGE
# ==========================================

elif page == "About Models":
    st.title("About Machine Learning Models")
    st.markdown(
        '<p class="subtitle">MEATEKA uses five Machine Learning algorithms '
        "to predict social media engagement.</p>",
        unsafe_allow_html=True,
    )
    st.markdown("---")

    st.subheader("Model Comparison Overview")
    comparison_df = pd.DataFrame(
        [
            {
                "Algorithm": "Decision Tree",
                "Type": "Tree-Based",
                "Probability Support": "Yes",
                "Best For": "Interpretable rule-based splits",
            },
            {
                "Algorithm": "K-Nearest Neighbors",
                "Type": "Instance-Based",
                "Probability Support": "Yes",
                "Best For": "Matching similar historical posts",
            },
            {
                "Algorithm": "Gaussian Naive Bayes",
                "Type": "Probabilistic",
                "Probability Support": "Yes",
                "Best For": "Fast baseline probability scoring",
            },
            {
                "Algorithm": "Random Forest",
                "Type": "Ensemble (Trees)",
                "Probability Support": "Yes",
                "Best For": "Balanced accuracy across mixed features",
            },
            {
                "Algorithm": "Logistic Regression",
                "Type": "Linear Classifier",
                "Probability Support": "Yes",
                "Best For": "Smooth class probability estimates",
            },
        ]
    )
    st.dataframe(comparison_df, use_container_width=True, hide_index=True)

    st.markdown("---")
    st.subheader("Algorithm Details")

    model_details = {
        "Decision Tree": {
            "summary": "Uses a tree-like structure to make predictions by splitting features along decision rules.",
            "strength": "Easy to read and interpret feature thresholds.",
        },
        "K-Nearest Neighbors": {
            "summary": "Predicts engagement by comparing a post against the most similar historical posts.",
            "strength": "Captures local patterns without assuming a strict formula.",
        },
        "Gaussian Naive Bayes": {
            "summary": "Uses probability and statistical assumptions to estimate class likelihoods.",
            "strength": "Fast training and prediction on tabular features.",
        },
        "Random Forest": {
            "summary": "Combines multiple decision trees and averages their votes to improve accuracy.",
            "strength": "Reduces overfitting and handles mixed numerical/categorical data well.",
        },
        "Logistic Regression": {
            "summary": "Uses statistical weighting to estimate probabilities for each engagement class.",
            "strength": "Provides clear, calibrated probability estimates.",
        },
    }

    for name, info in model_details.items():
        with st.expander(name):
            st.write(info["summary"])
            st.caption(f"Strength: {info['strength']}")

    # st.markdown("---")
    # st.subheader("Input Features Used")
    # st.write(
    #     "Each prediction evaluates **11 post and creator attributes**: "
    #     "`Follower_Count`, `Platform`, `Is_Verified`, `Content_Type`, `Category`, "
    #     "`Sentiment`, `Content_Length`, `Hashtag_Count`, `Has_Media`, `Day_of_Week`, "
    #     "and `Hour_of_Day`."
    # )

    st.markdown("---")
    st.subheader("Engagement Categories")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """<div style="background-color: #FCEAEA; padding: 20px; border-radius: 12px; text-align: center;">
<h2 style="color: #B91C1C !important; margin-bottom: 6px;">LOW</h2>
<p style="color: #7F1D1D !important; margin: 0;">Low predicted engagement</p>
</div>""",
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """<div style="background-color: #FFF4DF; padding: 20px; border-radius: 12px; text-align: center;">
<h2 style="color: #B45309 !important; margin-bottom: 6px;">MEDIUM</h2>
<p style="color: #78350F !important; margin: 0;">Medium predicted engagement</p>
</div>""",
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            """<div style="background-color: #E2E8F0; padding: 20px; border-radius: 12px; text-align: center;">
<h2 style="color: #1E3A8A !important; margin-bottom: 6px;">HIGH</h2>
<p style="color: #1E293B !important; margin: 0;">High predicted engagement</p>
</div>""",
            unsafe_allow_html=True,
        )

    st.markdown("---")
    st.subheader("About MEATEKA")
    st.write(
        """
        MEATEKA is a Social Media Engagement Prediction Platform designed to help content creators
        and business owners make better content decisions using Machine Learning.

        **Our slogan:** Know What to Create. Where to Post. When to Post.
        """
    )
    st.info(
        "MEATEKA provides predictions based on trained machine learning models. "
        "Actual social media engagement may vary."
    )