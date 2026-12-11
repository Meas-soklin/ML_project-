# ML_project-
My final project idea is Meateka, a platform that helps content creators and business owners improve their social media content. The problem is that many creators and business owners struggle to choose the right content, platform, and posting time to reach their target audience.
# 📊 Social Media Engagement Tier Predictor

An end-to-end machine learning project and interactive **Streamlit** web application that predicts whether a social media post will achieve **Low**, **Medium**, or **High** engagement based on creator profile attributes and post metadata.

---

## 🎯 Project Overview
- **Goal:** Classify social media posts into three engagement tiers (`Low`, `Medium`, `High`) to help creators and marketers optimize content strategy before publishing.
- **Tech Stack:** Python, Pandas, Scikit-Learn, Joblib, Streamlit.
- **Current Status:** Data preprocessing and the Decision Tree model (`Sokeng`) are integrated into the Streamlit web app; additional team models are in training and will be connected prior to final deployment.

---

## 📁 Repository Structure

```text
ML_project-/
├── App/
│   └── app.py                               # Interactive Streamlit web application
├── Data/
│   ├── processed/
│   │   ├── X_train.csv                      # Training features
│   │   ├── X_test.csv                       # Testing features
│   │   ├── y_train.csv                      # Training target labels
│   │   └── y_test.csv                       # Testing target labels
│   ├── Clean_data_process_project_ML.ipynb  # Data cleaning & train/test split
│   ├── social_media_cleaned_data.csv
│   └── social_media_engagement_raw_dataset.csv
├── Model/                                   # Saved team model pipelines (.joblib)
├── Notebook/
│   ├── 02_sokeng_decision_tree.ipynb        # Decision Tree training & evaluation
│   └── [teammate_model_notebook.ipynb]      # Additional team model notebooks
├── Results/
│   ├── decision_tree_pipeline.joblib        # Saved Decision Tree pipeline
│   └── sokeng_decision_tree.csv             # Model evaluation metrics
├── slides/                                  # Presentation deck & supporting files
├── requirements.txt                         # Python dependencies
└── README.md                                # Project documentation

🧠 Input Features & Target Variable
The models use 12 input features grouped into three categories:

1 Creator Profile: Follower_Count, Platform, Influencer_Tier, Is_Verified

2 Post Content: Content_Type, Category, Content_Length, Hashtag_Count, Has_Media

3 Timing & Context: Day_of_Week, Hour_of_Day, Sentiment

4 Target Variable: Engagement_Level (Low, Medium, High)

🤖 Models & Evaluation 
Model          Team Member     Accuracy   F1-Score (Weighted)    Saved Pipeline Path
Decision Tree	Sokeng	    [e.g., 0.82]    [e.g., 0.81]	Results/decision_tree_pipeline.
                                                                                     joblib

🚀 How to Run the Web App Locally
Clone the repository

Bash
git clone [paste-your-github-repo-url-here]
cd ML_project-
Install required libraries

Bash
pip install -r requirements.txt
Run the Streamlit application

Bash
streamlit run App/app.py
Open in your browser

Go to http://localhost:8501

Select a model from the sidebar, choose a Quick Fill Sample Scenario or customize the 3 tabs, and click Predict Engagement Tier.                                                                                    