import os
import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Social Media Engagement Predictor", layout="wide")

st.title("Social Media Engagement Predictor")
st.write("Enter information about a social media post to predict its engagement level.")

# Choose a model
models = {
    "Decision Tree": "Results/decision_tree_pipeline.joblib",
    "K-Nearest Neighbors": "Results/kanika_knn_pipeline.joblib",
    "Gaussian Naive Bayes": "Results/gaussian_nb_model.joblib",
    "Random Forest": "Results/random_forest_pipeline.joblib",
    "Logistic Regression": "Results/logistic_regression.joblib",
}

model_name = st.selectbox("Choose a model", list(models.keys()))
model_path = models[model_name]

# Creator information
st.header("Creator Information")
follower_count = st.number_input("Follower Count", min_value=0, value=25000, step=500)
platform = st.selectbox("Platform", ["TikTok", "Instagram", "Facebook", "YouTube", "Twitter"])
is_verified = st.selectbox("Verified Account", [False, True])

# Post information
st.header("Post Information")
content_type = st.selectbox("Content Type", ["Video", "Image", "Carousel", "Text", "Reel", "Story"])
category = st.selectbox(
    "Category",
    ["Travel", "Tech", "Lifestyle", "Food", "Fashion", "Education", "Entertainment"],
)
content_length = st.number_input("Content Length", min_value=1, max_value=1000, value=120)
hashtag_count = st.number_input("Hashtag Count", min_value=0, max_value=30, value=4)
has_media = st.selectbox("Has Media", [True, False])
sentiment = st.selectbox("Sentiment", ["Positive", "Neutral", "Negative"])

# Posting time
st.header("Posting Time")
day_of_week = st.selectbox(
    "Day of Week",
    ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
)
hour_of_day = st.slider("Hour of Day", min_value=0, max_value=23, value=14)

# Get influencer tier from follower count
if follower_count < 1000:
    influencer_tier = "Nano-tier"
elif follower_count < 10000:
    influencer_tier = "Micro-tier"
elif follower_count < 100000:
    influencer_tier = "Mid-tier"
elif follower_count < 1000000:
    influencer_tier = "Macro-tier"
else:
    influencer_tier = "Mega-tier"

# Make a prediction
if st.button("Predict Engagement Level"):
    if not os.path.exists(model_path):
        st.error("The selected model file was not found. Check the Results folder.")
    else:
        model = joblib.load(model_path)

        input_data = pd.DataFrame([{
            "Follower_Count": follower_count,
            "Platform": platform,
            "Hashtag_Count": hashtag_count,
            "Content_Length": content_length,
            "Content_Type": content_type,
            "Has_Media": has_media,
            "Hour_of_Day": hour_of_day,
            "Day_of_Week": day_of_week,
            "Category": category,
            "Influencer_Tier": influencer_tier,
            "Sentiment": sentiment,
            "Is_Verified": is_verified,
        }])

        prediction = model.predict(input_data)[0]

        st.subheader("Prediction")
        st.success(f"Predicted Engagement Level: {prediction}")

        if hasattr(model, "predict_proba"):
            probabilities = model.predict_proba(input_data)[0]
            results = pd.DataFrame({
                "Engagement Level": model.classes_,
                "Probability": probabilities,
            })
            st.subheader("Prediction Probabilities")
            st.bar_chart(results.set_index("Engagement Level"))

        with st.expander("View input data"):
            st.dataframe(input_data)
