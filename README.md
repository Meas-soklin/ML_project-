# MEATEKA - Social Media Engagement Prediction

## 1. Project Overview
MEATEKA is a machine learning project that predicts the engagement level of social media posts. Content creators can enter post and creator details to estimate how a post may perform.

* **Business Question:** How can machine learning help predict the engagement level of social media posts based on their content, platform, and posting information?
* **Problem Type:** Multi-class Classification
* **Target Variable:** Engagement Level (`Low`, `Medium`, `High`)

## 2. Dataset
This project uses `social_media_cleaned_data.csv`, which we cleaned from `social_media_engagement_raw_data.csv`.

* **Rows:** 3,025
* **Columns:** 20
* **Content:** 3 social media platforms, content type, category, sentiment, hashtags, content length, posting time, and engagement metrics (likes, comments, shares, views, saves, engagement rate)
* **Dataset Source:** Kaggle
* **Dataset Link:** [Social Media Engagement Dataset](https://www.kaggle.com/datasets/aviral342/social-media-engagement-dataset)

## 3. Machine Learning Models and Results
Our group trained and compared five classification models:
1. Decision Tree
2. K-Nearest Neighbors (KNN)
3. Gaussian Naive Bayes
4. Random Forest
5. Logistic Regression

The full comparison is saved in `Results/model_comparison.csv`.

| Metric / Selection | Value |
| :--- | :--- |
| Test Accuracy (Decision Tree) | 71.40% |
| Macro F1 Score (Decision Tree) | 0.7093 |
| **Recommended Model** | **Decision Tree** |

The Decision Tree is recommended because it gives a good balance of performance and is easy to explain.

## 4. Project Structure
```text
ML_project-/
├── App/
│   └── app.py
├── Data/
│   ├── processed/
│   ├── Clean_data_process_project_MI.ipynb
│   ├── social_media_cleaned_data.csv
│   └── social_media_engagement_raw_data.csv
├── Model/
├── Notebook/
│   ├── 02_sokeng_decision_tree.ipynb
│   ├── 03_kanika_k-NN.ipynb
│   ├── gaussian_naive_bayes.ipynb
│   ├── Logistic_regression.ipynb
│   └── Soklin_random_forest.ipynb
├── Results/
│   ├── decision_tree_pipeline.joblib
│   ├── kanika_knn_pipeline.joblib
│   ├── gaussian_nb_model.joblib
│   ├── random_forest_pipeline.joblib
│   ├── logistic_regression.joblib
│   └── model_comparison.csv
└── README.md
```

## 5. How to Run the Project

**Step 1: Clone the repository**
```bash
git clone https://github.com/Meas-soklin/ML_project-.git
cd ML_project-
```

**Step 2: Install the libraries**
```bash
pip install streamlit pandas numpy scikit-learn joblib matplotlib seaborn
```

**Step 3: Run the notebooks**
* Run `Data/Clean_data_process_project_MI.ipynb` to see the data cleaning.
* Open any notebook in `Notebook/` with Jupyter, VS Code, or Google Colab and run the cells in order.

**Step 4: Run the Streamlit app**
```bash
streamlit run App/app.py
```
On Windows, if `streamlit` is not found, use:
```bash
py -m streamlit run App/app.py
```

## 6. How to Use MEATEKA
1. Open the MEATEKA app in your browser.
2. Select a machine learning model.
3. Choose a sample scenario or enter your own creator and post information.
4. Click **Predict Engagement**.
5. View the predicted engagement level and the class probabilities (if the model supports them).

## 7. Application Screenshot
![MEATEKA App](docs/meateka_app.png)

## 8. Group Members
| Name | GitHub Username | Algorithm | Notebook |
| :--- | :--- | :--- | :--- |
| Sokeng | [sokeng2636-ctrl](https://github.com/sokeng2636-ctrl) | Decision Tree | `Notebook/02_sokeng_decision_tree.ipynb` |
| Kanika | [kanikathea-blip](https://github.com/kanikathea-blip) | K-Nearest Neighbors | `Notebook/03_kanika_k-NN.ipynb` |
| Anna | [Anna-dotcom-ai](https://github.com/Anna-dotcom-ai) | Gaussian Naive Bayes | `Notebook/gaussian_naive_bayes.ipynb` |
| Soklin | [Meas-soklin](https://github.com/Meas-soklin) | Random Forest | `Notebook/Soklin_random_forest.ipynb` |
| Dane | [Dane-danavi](https://github.com/Dane-danavi) | Logistic Regression | `Notebook/Logistic_regression.ipynb` |

## 9. Tools and Technologies
* **Programming and Data:** Python, Pandas, NumPy
* **Visualization:** Matplotlib, Seaborn
* **Machine Learning:** Scikit-learn, Joblib
* **App and Notebooks:** Streamlit, Jupyter Notebook, Google Colab, VS Code
* **Version Control:** Git, GitHub

## 10. Conclusion
MEATEKA shows how machine learning can predict social media engagement levels. By comparing five algorithms, we chose the Decision Tree model for our app.