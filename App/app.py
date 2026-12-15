

# import os
# import altair as alt
# import joblib
# import pandas as pd
# import streamlit as st

# MAX_UPLOAD_SIZE_MB = 1024
# os.environ.setdefault("STREAMLIT_SERVER_MAX_UPLOAD_SIZE", str(MAX_UPLOAD_SIZE_MB))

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
#     padding-top: 3.5rem !important;
#     padding-bottom: 2.5rem !important;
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
#     line-height: 1.2 !important;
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

# /* File Uploader Box */
# [data-testid="stFileUploader"] section {
#     background-color: #FFFFFF !important;
#     border: 1px dashed #94A3B8 !important;
#     border-radius: 12px !important;
# }

# [data-testid="stFileUploader"] section * {
#     color: #1E293B !important;
# }

# [data-testid="stFileUploader"] button {
#     background-color: #EFF6FF !important;
#     color: #1E3A8A !important;
#     border: 1px solid #BFDBFE !important;
#     border-radius: 8px !important;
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

# /* Override Streamlit alerts/success/warning/info to clean blue/gray */
# div[data-testid="stAlert"],
# div[data-testid="stAlert"] > div {
#     background-color: #EFF6FF !important;
#     border: 1px solid #BFDBFE !important;
#     color: #1E3A8A !important;
#     border-radius: 10px !important;
# }

# div[data-testid="stAlert"] *,
# div[data-testid="stAlert"] svg {
#     color: #1E3A8A !important;
#     fill: #1E3A8A !important;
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
#     color: #93C5FD !important;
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

# .video-meta-card {
#     background-color: #FFFFFF;
#     border: 1px solid #DCE6F5;
#     border-radius: 12px;
#     padding: 16px 18px;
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

# MODEL_PATH = "Results/best_model.joblib"
# MODEL_LABEL = "best_model.joblib"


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


# def get_optimization_tips(
#     prediction, has_media, hashtag_count, hour_of_day, content_type, has_video
# ):
#     tips = []
#     if not has_media and not has_video:
#         tips.append("Add visual media (image, video, or reel) to boost scroll-stopping power.")
#     if has_video and content_type == "Text":
#         tips.append("Since you uploaded a video, consider setting Content Type to Video or Reel.")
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


# def create_probability_chart(results_df: pd.DataFrame) -> alt.Chart:
#     chart_df = results_df.copy()
#     chart_df["Label"] = chart_df["Probability"].map(lambda p: f"{p:.1f}%")

#     color_scale = alt.Scale(
#         domain=["High", "Medium", "Low"],
#         range=["#2563EB", "#0F1E3A", "#64748B"],
#     )

#     bars = (
#         alt.Chart(chart_df)
#         .mark_bar(cornerRadiusEnd=8, height=34)
#         .encode(
#             x=alt.X(
#                 "Probability:Q",
#                 title="Probability (%)",
#                 scale=alt.Scale(domain=[0, 100]),
#                 axis=alt.Axis(
#                     grid=True,
#                     gridColor="#E2E8F0",
#                     labelColor="#334155",
#                     titleColor="#132238",
#                 ),
#             ),
#             y=alt.Y(
#                 "Engagement Level:N",
#                 sort="-x",
#                 title=None,
#                 axis=alt.Axis(
#                     labelColor="#0F1E3A",
#                     labelFontWeight="bold",
#                     labelFontSize=13,
#                 ),
#             ),
#             color=alt.Color("Engagement Level:N", scale=color_scale, legend=None),
#             tooltip=[
#                 alt.Tooltip("Engagement Level:N", title="Engagement Level"),
#                 alt.Tooltip("Probability:Q", title="Probability (%)", format=".2f"),
#             ],
#         )
#     )

#     labels = (
#         alt.Chart(chart_df)
#         .mark_text(align="left", dx=8, fontWeight="bold", fontSize=13, color="#0F1E3A")
#         .encode(
#             x=alt.X("Probability:Q"),
#             y=alt.Y("Engagement Level:N", sort="-x"),
#             text=alt.Text("Label:N"),
#         )
#     )

#     return (
#         (bars + labels)
#         .properties(height=180, background="transparent")
#         .configure_view(strokeOpacity=0)
#     )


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

# page = st.sidebar.radio("NAVIGATION", ["Dashboard", "About Model"])

# st.sidebar.markdown("---")

# st.sidebar.markdown(
#     """<div style="background-color: #1B3B6F; padding: 14px; border-radius: 12px;">
# <div style="color: #FFFFFF; font-weight: 700; margin-bottom: 4px;">Welcome to MEATEKA!</div>
# <div style="color: #DBEAFE; font-size: 12px; line-height: 1.4;">Make smarter content decisions with machine learning.</div>
# </div>""",
#     unsafe_allow_html=True,
# )

# st.sidebar.markdown("<br>", unsafe_allow_html=True)
# st.sidebar.caption("MEATEKA 2026")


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
#     col1.metric("Active Model", "1", MODEL_LABEL)
#     col2.metric("Supported Platforms", "3", "TikTok / IG / FB")
#     col3.metric("Engagement Classes", "3", "Low / Medium / High")
#     col4.metric("Post Features", "11", "Creator & Content")

#     st.markdown("---")

#     # ======================================
#     # VIDEO UPLOAD & PREVIEW
#     # ======================================
#     st.subheader("Video Upload (Optional)")
#     upload_col, preview_col = st.columns([1.15, 1])

#     with upload_col:
#         uploaded_video = st.file_uploader(
#             f"Upload Video File (Max {MAX_UPLOAD_SIZE_MB} MB)",
#             type=["mp4", "mov", "m4v", "webm"],
#             help="Preview your video and optionally prefill media and video format settings.",
#         )

#         autofill_video_fields = False
#         if uploaded_video is not None:
#             file_size_mb = uploaded_video.size / (1024 * 1024)
#             st.markdown(
#                 f"""<div class="video-meta-card">
# <div style="color: #0F1E3A; font-weight: 700; margin-bottom: 6px;">Uploaded File Details</div>
# <div style="color: #334155; font-size: 14px;">File Name: <strong>{uploaded_video.name}</strong></div>
# <div style="color: #334155; font-size: 14px;">File Size: <strong>{file_size_mb:.2f} MB</strong></div>
# <div style="color: #475569; font-size: 13px; margin-top: 6px;">Complete your creator, post, and schedule details below before predicting.</div>
# </div>""",
#                 unsafe_allow_html=True,
#             )
#             autofill_video_fields = st.checkbox(
#                 "Set Has Media to Yes and default Content Type to Video",
#                 value=True,
#             )

#     with preview_col:
#         if uploaded_video is not None:
#             st.video(uploaded_video)
#         else:
#             st.info(
#                 "No video uploaded yet. You can upload a video to preview it here "
#                 "or fill out the post information form directly below."
#             )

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
#                 value=25000,
#                 step=500,
#             )

#         with col2:
#             platforms = ["TikTok", "Instagram", "Facebook"]
#             platform = st.selectbox("Platform", platforms, index=0)

#         with col3:
#             is_verified = st.selectbox(
#                 "Verified Account",
#                 [False, True],
#                 index=0,
#                 format_func=lambda x: "Yes" if x else "No",
#             )

#         st.markdown("---")
#         st.markdown("### Post Information")
#         col1, col2, col3 = st.columns(3)

#         default_content_index = 0 if (uploaded_video is not None and autofill_video_fields) else 0
#         default_media_index = 0 if (uploaded_video is not None and autofill_video_fields) else 0

#         with col1:
#             content_types = ["Video", "Image", "Carousel", "Text", "Reel", "Story"]
#             content_type = st.selectbox(
#                 "Content Type", content_types, index=default_content_index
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
#             category = st.selectbox("Category", categories, index=0)

#         with col3:
#             sentiments = ["Positive", "Neutral", "Negative"]
#             sentiment = st.selectbox("Sentiment", sentiments, index=0)

#         col1, col2, col3 = st.columns(3)

#         with col1:
#             content_length = st.number_input(
#                 "Content Length (characters)",
#                 min_value=1,
#                 max_value=1000,
#                 value=120,
#             )

#         with col2:
#             hashtag_count = st.number_input(
#                 "Hashtag Count",
#                 min_value=0,
#                 max_value=30,
#                 value=4,
#             )

#         with col3:
#             has_media = st.selectbox(
#                 "Has Media",
#                 [True, False],
#                 index=default_media_index,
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
#             day_of_week = st.selectbox("Day of Week", days, index=0)

#         with col2:
#             hour_of_day = st.slider(
#                 "Hour of Day",
#                 min_value=0,
#                 max_value=23,
#                 value=14,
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
#         if not os.path.exists(MODEL_PATH):
#             st.error("Model file not found! Please make sure Results/best_model.joblib exists.")
#         else:
#             try:
#                 model = load_model(MODEL_PATH)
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

#                 video_label = (
#                     f" | Video: <strong>{uploaded_video.name}</strong>"
#                     if uploaded_video is not None
#                     else ""
#                 )

#                 st.markdown(
#                     f"""<div class="result-card">
# <p>YOUR PREDICTED ENGAGEMENT LEVEL</p>
# <h1 class="{result_class}">{prediction}</h1>
# <p>Model: <strong>{MODEL_LABEL}</strong> | Platform: <strong>{platform}</strong>{video_label}</p>
# </div>""",
#                     unsafe_allow_html=True,
#                 )

#                 # ACTIONABLE TIPS
#                 tips = get_optimization_tips(
#                     prediction,
#                     has_media,
#                     hashtag_count,
#                     hour_of_day,
#                     content_type,
#                     uploaded_video is not None,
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
#                         prob_chart = create_probability_chart(results)
#                         st.altair_chart(prob_chart, use_container_width=True, theme=None)

#                     with col2:
#                         st.markdown("#### Confidence Scores")
#                         for _, row in results.iterrows():
#                             st.write(f"**{row['Engagement Level']}**")
#                             st.progress(float(row["Probability"]) / 100)
#                             st.caption(f"{row['Probability']:.2f}%")

#             except Exception as e:
#                 st.error(f"Prediction Error: {str(e)}")


# # ==========================================
# # 6. ABOUT MODEL PAGE
# # ==========================================

# elif page == "About Model":
#     st.title("About Machine Learning Model")
#     st.markdown(
#         '<p class="subtitle">MEATEKA uses a trained machine learning pipeline '
#         f"(<code>{MODEL_LABEL}</code>) to predict social media engagement.</p>",
#         unsafe_allow_html=True,
#     )
#     st.markdown("---")

#     st.subheader("Model Overview")
#     overview_df = pd.DataFrame(
#         [
#             {
#                 "Artifact": MODEL_LABEL,
#                 "Location": MODEL_PATH,
#                 "Target Classes": "Low, Medium, High",
#                 "Supported Platforms": "TikTok, Instagram, Facebook",
#             }
#         ]
#     )
#     st.dataframe(overview_df, use_container_width=True, hide_index=True)

#     st.markdown("---")
#     st.subheader("Engagement Categories")

#     col1, col2, col3 = st.columns(3)

#     with col1:
#         st.markdown(
#             """<div style="background-color: #FCEAEA; padding: 20px; border-radius: 12px; text-align: center;">
# <h2 style="color: #B91C1C !important; margin-bottom: 6px;">LOW</h2>
# <p style="color: #7F1D1D !important; margin: 0;">Low predicted engagement</p>
# </div>""",
#             unsafe_allow_html=True,
#         )

#     with col2:
#         st.markdown(
#             """<div style="background-color: #FFF4DF; padding: 20px; border-radius: 12px; text-align: center;">
# <h2 style="color: #B45309 !important; margin-bottom: 6px;">MEDIUM</h2>
# <p style="color: #78350F !important; margin: 0;">Medium predicted engagement</p>
# </div>""",
#             unsafe_allow_html=True,
#         )

#     with col3:
#         st.markdown(
#             """<div style="background-color: #E2E8F0; padding: 20px; border-radius: 12px; text-align: center;">
# <h2 style="color: #1E3A8A !important; margin-bottom: 6px;">HIGH</h2>
# <p style="color: #1E293B !important; margin: 0;">High predicted engagement</p>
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
#         "MEATEKA provides predictions based on a trained machine learning model. "
#         "Actual social media engagement may vary."
#     )



import os
import altair as alt
import joblib
import pandas as pd
from pyparsing import line
import streamlit as st

MAX_UPLOAD_SIZE_MB = 1024
os.environ.setdefault("STREAMLIT_SERVER_MAX_UPLOAD_SIZE", str(MAX_UPLOAD_SIZE_MB))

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

/* File Uploader Box */
[data-testid="stFileUploader"] section {
    background-color: #FFFFFF !important;
    border: 1px dashed #94A3B8 !important;
    border-radius: 12px !important;
}

[data-testid="stFileUploader"] section * {
    color: #1E293B !important;
}

[data-testid="stFileUploader"] button {
    background-color: #EFF6FF !important;
    color: #1E3A8A !important;
    border: 1px solid #BFDBFE !important;
    border-radius: 8px !important;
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

.video-meta-card {
    background-color: #FFFFFF;
    border: 1px solid #DCE6F5;
    border-radius: 12px;
    padding: 16px 18px;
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
# 3. HELPER FUNCTIONS & MODEL REGISTRY
# ==========================================

# Register all your models here. Update filenames/labels to match your Results/ folder.
MODELS = {
    "Best Model (best_model.joblib)": {
        "path": "Results/best_model.joblib",
        "role": "Primary / Best Overall",
    },
    "Decision Tree (decision_tree_pipeline.joblib)": {
        "path": "Results/decision_tree_pipeline.joblib",
        "role": "Interpretable Rule-Based",
    },
    "k-NN (knn_pipeline.joblib)": {
        "path": "Results/kanika_knn_pipeline.joblib",
        "role": "Neighbor-Based Classifier",
    },
    "Random Forest (random_forest_pipeline.joblib)": {
        "path": "Results/random_forest_pipeline.joblib",
        "role": "Ensemble Tree Classifier",
    },
    "Logistic Regression (logistic_regression.joblib)": {
        "path": "Results/logistic_regression.joblib",
        "role": "Linear Baseline",
    },
}

COMPARE_ALL_LABEL = "Compare All Models"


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


def get_available_models() -> dict:
    return {
        name: meta
        for name, meta in MODELS.items()
        if os.path.exists(meta["path"])
    }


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


def get_optimization_tips(
    prediction, has_media, hashtag_count, hour_of_day, content_type, has_video
):
    tips = []
    if not has_media and not has_video:
        tips.append("Add visual media (image, video, or reel) to boost scroll-stopping power.")
    if has_video and content_type == "Text":
        tips.append("Since you uploaded a video, consider setting Content Type to Video or Reel.")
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


def create_probability_chart(results_df: pd.DataFrame) -> alt.Chart:
    chart_df = results_df.copy()
    chart_df["Label"] = chart_df["Probability"].map(lambda p: f"{p:.1f}%")

    color_scale = alt.Scale(
        domain=["High", "Medium", "Low"],
        range=["#2563EB", "#0F1E3A", "#64748B"],
    )

    bars = (
        alt.Chart(chart_df)
        .mark_bar(cornerRadiusEnd=8, height=34)
        .encode(
            x=alt.X(
                "Probability:Q",
                title="Probability (%)",
                scale=alt.Scale(domain=[0, 100]),
                axis=alt.Axis(
                    grid=True,
                    gridColor="#E2E8F0",
                    labelColor="#334155",
                    titleColor="#132238",
                ),
            ),
            y=alt.Y(
                "Engagement Level:N",
                sort="-x",
                title=None,
                axis=alt.Axis(
                    labelColor="#0F1E3A",
                    labelFontWeight="bold",
                    labelFontSize=13,
                ),
            ),
            color=alt.Color("Engagement Level:N", scale=color_scale, legend=None),
            tooltip=[
                alt.Tooltip("Engagement Level:N", title="Engagement Level"),
                alt.Tooltip("Probability:Q", title="Probability (%)", format=".2f"),
            ],
        )
    )

    labels = (
        alt.Chart(chart_df)
        .mark_text(align="left", dx=8, fontWeight="bold", fontSize=13, color="#0F1E3A")
        .encode(
            x=alt.X("Probability:Q"),
            y=alt.Y("Engagement Level:N", sort="-x"),
            text=alt.Text("Label:N"),
        )
    )

    return (
        (bars + labels)
        .properties(height=180, background="transparent")
        .configure_view(strokeOpacity=0)
    )


def render_single_model_breakdown(model, model_input: pd.DataFrame, model_name: str):
    prediction = model.predict(model_input)[0]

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
<p>Model: <strong>{model_name}</strong></p>
</div>""",
        unsafe_allow_html=True,
    )

    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(model_input)[0]
        results = pd.DataFrame(
            {
                "Engagement Level": model.classes_,
                "Probability": probabilities * 100,
            }
        ).sort_values(by="Probability", ascending=False)

        col1, col2 = st.columns([1.5, 1])

        with col1:
            st.markdown("#### Probability Distribution")
            prob_chart = create_probability_chart(results)
            st.altair_chart(prob_chart, use_container_width=True, theme=None)

        with col2:
            st.markdown("#### Confidence Scores")
            for _, row in results.iterrows():
                st.write(f"**{row['Engagement Level']}**")
                st.progress(float(row["Probability"]) / 100)
                st.caption(f"{row['Probability']:.2f}%")
    else:
        st.info(f"`{model_name}` does not expose probability estimates (`predict_proba`).")

    return prediction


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

page = st.sidebar.radio("NAVIGATION", ["Dashboard", "About Model"])

st.sidebar.markdown("---")

st.sidebar.markdown(
    """<div style="background-color: #1B3B6F; padding: 14px; border-radius: 12px;">
<div style="color: #FFFFFF; font-weight: 700; margin-bottom: 4px;">Welcome to MEATEKA!</div>
<div style="color: #DBEAFE; font-size: 12px; line-height: 1.4;">Make smarter content decisions with machine learning.</div>
</div>""",
    unsafe_allow_html=True,
)

st.sidebar.markdown("<br>", unsafe_allow_html=True)
st.sidebar.caption("MEATEKA 2026")


# ==========================================
# 5. DASHBOARD PAGE
# ==========================================

if page == "Dashboard":
    available_models = get_available_models()
    missing_models = [name for name in MODELS if name not in available_models]

    st.title("MEATEKA Dashboard")
    st.markdown(
        '<p class="subtitle">Know What to Create. Where to Post. When to Post.<br>'
        "Predict social media engagement using Machine Learning.</p>",
        unsafe_allow_html=True,
    )
    st.markdown("---")

    if missing_models:
        st.info(
            f"Connected {len(available_models)} of {len(MODELS)} registered models. "
            f"Unfound files skipped: {', '.join(MODELS[m]['path'] for m in missing_models)}."
        )

    # TOP METRICS
    st.subheader("Your Prediction Workspace")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric(
        "Connected Models",
        str(len(available_models)),
        f"of {len(MODELS)} registered",
    )
    col2.metric("Supported Platforms", "3", "TikTok / IG / FB")
    col3.metric("Engagement Classes", "3", "Low / Medium / High")
    col4.metric("Post Features", "11", "Creator & Content")

    st.markdown("---")

    # ======================================
    # VIDEO UPLOAD & PREVIEW
    # ======================================
    st.subheader("Video Upload (Optional)")
    upload_col, preview_col = st.columns([1.15, 1])

    with upload_col:
        uploaded_video = st.file_uploader(
            f"Upload Video File (Max {MAX_UPLOAD_SIZE_MB} MB)",
            type=["mp4", "mov", "m4v", "webm"],
            help="Preview your video and optionally prefill media and video format settings.",
        )

        autofill_video_fields = False
        if uploaded_video is not None:
            file_size_mb = uploaded_video.size / (1024 * 1024)
            st.markdown(
                f"""<div class="video-meta-card">
<div style="color: #0F1E3A; font-weight: 700; margin-bottom: 6px;">Uploaded File Details</div>
<div style="color: #334155; font-size: 14px;">File Name: <strong>{uploaded_video.name}</strong></div>
<div style="color: #334155; font-size: 14px;">File Size: <strong>{file_size_mb:.2f} MB</strong></div>
<div style="color: #475569; font-size: 13px; margin-top: 6px;">Complete your creator, post, and schedule details below before predicting.</div>
</div>""",
                unsafe_allow_html=True,
            )
            autofill_video_fields = st.checkbox(
                "Set Has Media to Yes and default Content Type to Video",
                value=True,
            )

    with preview_col:
        if uploaded_video is not None:
            st.video(uploaded_video)
        else:
            st.info(
                "No video uploaded yet. You can upload a video to preview it here "
                "or fill out the post information form directly below."
            )

    st.markdown("---")

    # ======================================
    # INPUT FORM
    # ======================================
    st.subheader("Post Information")

    with st.form("prediction_form"):
        st.markdown("### Model Selection")
        model_options = list(available_models.keys())
        if len(model_options) > 1:
            model_options.append(COMPARE_ALL_LABEL)

        selected_model_option = st.selectbox(
            "Choose Model (Best Model selected by default)",
            options=model_options if model_options else list(MODELS.keys()),
            index=0,
            help="Select a single model or choose 'Compare All Models' to run every available model together.",
        )

        st.markdown("---")
        st.markdown("### Creator Information")
        col1, col2, col3 = st.columns(3)

        with col1:
            follower_count = st.number_input(
                "Follower Count",
                min_value=0,
                value=25000,
                step=500,
            )

        with col2:
            platforms = ["TikTok", "Instagram", "Facebook"]
            platform = st.selectbox("Platform", platforms, index=0)

        with col3:
            is_verified = st.selectbox(
                "Verified Account",
                [False, True],
                index=0,
                format_func=lambda x: "Yes" if x else "No",
            )

        st.markdown("---")
        st.markdown("### Post Information")
        col1, col2, col3 = st.columns(3)

        default_content_index = 0 if (uploaded_video is not None and autofill_video_fields) else 0
        default_media_index = 0 if (uploaded_video is not None and autofill_video_fields) else 0

        with col1:
            content_types = ["Video", "Image", "Carousel", "Text", "Reel", "Story"]
            content_type = st.selectbox(
                "Content Type", content_types, index=default_content_index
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
            category = st.selectbox("Category", categories, index=0)

        with col3:
            sentiments = ["Positive", "Neutral", "Negative"]
            sentiment = st.selectbox("Sentiment", sentiments, index=0)

        col1, col2, col3 = st.columns(3)

        with col1:
            content_length = st.number_input(
                "Content Length (characters)",
                min_value=1,
                max_value=1000,
                value=120,
            )

        with col2:
            hashtag_count = st.number_input(
                "Hashtag Count",
                min_value=0,
                max_value=30,
                value=4,
            )

        with col3:
            has_media = st.selectbox(
                "Has Media",
                [True, False],
                index=default_media_index,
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
            day_of_week = st.selectbox("Day of Week", days, index=0)

        with col2:
            hour_of_day = st.slider(
                "Hour of Day",
                min_value=0,
                max_value=23,
                value=14,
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
        if not available_models:
            st.error(
                "No model files found! Please place your .joblib models inside the Results/ folder."
            )
        else:
            try:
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

                st.markdown("---")
                st.subheader("Prediction Results")

                if selected_model_option == COMPARE_ALL_LABEL:
                    comparison_rows = []
                    loaded_bundle = {}

                    for m_name, m_meta in available_models.items():
                        m_obj = load_model(m_meta["path"])
                        loaded_bundle[m_name] = m_obj
                        pred = m_obj.predict(model_input)[0]

                        row_data = {
                            "Model": m_name,
                            "Role": m_meta["role"],
                            "Predicted Level": pred,
                        }

                        if hasattr(m_obj, "predict_proba"):
                            probs = dict(zip(m_obj.classes_, m_obj.predict_proba(model_input)[0] * 100))
                            row_data["High (%)"] = round(probs.get("High", 0.0), 2)
                            row_data["Medium (%)"] = round(probs.get("Medium", 0.0), 2)
                            row_data["Low (%)"] = round(probs.get("Low", 0.0), 2)
                            row_data["Top Confidence (%)"] = round(max(probs.values()), 2)
                        else:
                            row_data["High (%)"] = None
                            row_data["Medium (%)"] = None
                            row_data["Low (%)"] = None
                            row_data["Top Confidence (%)"] = None

                        comparison_rows.append(row_data)

                    comp_df = pd.DataFrame(comparison_rows)
                    st.dataframe(comp_df, use_container_width=True, hide_index=True)

                    best_key = next(iter(available_models.keys()))
                    primary_prediction = comp_df.loc[comp_df["Model"] == best_key, "Predicted Level"].iloc[0]

                    with st.expander("Inspect Individual Model Breakdowns"):
                        for m_name, m_obj in loaded_bundle.items():
                            st.markdown(f"### {m_name}")
                            render_single_model_breakdown(m_obj, model_input, m_name)
                            st.markdown("---")
                else:
                    chosen_name = selected_model_option
                    model = load_model(available_models[chosen_name]["path"])
                    primary_prediction = render_single_model_breakdown(
                        model, model_input, chosen_name
                    )

                # ACTIONABLE TIPS
                tips = get_optimization_tips(
                    primary_prediction,
                    has_media,
                    hashtag_count,
                    hour_of_day,
                    content_type,
                    uploaded_video is not None,
                )
                st.markdown("#### Content Suggestions")
                tips_html = "<br>".join(f"- {t}" for t in tips)
                st.markdown(f'<div class="tip-box">{tips_html}</div>', unsafe_allow_html=True)

            except Exception as e:
                st.error(f"Prediction Error: {str(e)}")


# ==========================================
# 6. ABOUT MODEL PAGE
# ==========================================

elif page == "About Model":
    available_models = get_available_models()

    st.title("About Machine Learning Models")
    st.markdown(
        '<p class="subtitle">MEATEKA connects your best model alongside your full suite of '
        "trained classifiers to predict social media engagement.</p>",
        unsafe_allow_html=True,
    )
    st.markdown("---")

    st.subheader("Connected Models Registry")
    registry_rows = [
        {
            "Model Name": name,
            "Role": meta["role"],
            "File Path": meta["path"],
            "Status": "Available" if name in available_models else "File Not Found",
            "Target Classes": "Low, Medium, High",
            "Supported Platforms": "TikTok, Instagram, Facebook",
        }
        for name, meta in MODELS.items()
    ]
    st.dataframe(pd.DataFrame(registry_rows), use_container_width=True, hide_index=True)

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