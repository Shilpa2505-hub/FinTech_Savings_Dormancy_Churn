# FinTech Savings Account Dormancy and Customer Churn Prediction Using Machine Learning

## Project Information
- Name: Shilpa Thamarai Selvan
- Batch: AIML_V1-S-WE-T-B7

## 1. Project Overview
This project uses machine learning to predict customer churn in FinTech savings accounts. It analyses customer demographics, account activity, financial behaviour and engagement patterns to identify potential churn.

## 2. Project Objectives
- Perform Exploratory Data Analysis (EDA).
- Clean and preprocess customer data.
- Identify patterns associated with customer churn.
- Build and evaluate machine learning models.
- Store customer data in MySQL.
- Develop an interactive Streamlit dashboard.
- Predict individual customer churn risk.

## 3. Dataset
- Total records: 100,000
- Original features: 17
- Target variable: churn_90d
- Non-churn customers: 95,000
- Churn customers: 5,000
- Churn rate: 5%

## 4. Technologies Used
- Python, Pandas, NumPy
- Matplotlib, Seaborn
- Scikit-learn
- MySQL 8.4
- Streamlit
- Joblib
- Jupyter Notebook

## 5. Machine Learning Models
The project evaluates Logistic Regression, Decision Tree and Random Forest. Logistic Regression was selected as the primary model, prioritising churn identification. A classification threshold of 0.60 was selected using validation data.

## 6. Final Model Performance
| Metric | Test Result |
|---|---:|
| Accuracy | 82.58% |
| Precision | 13.69% |
| Recall | 46.80% |
| F1-score | 21.18% |
| ROC-AUC | 0.7391 |
| Average Precision | 0.1820 |

Confusion matrix:

| | Predicted Non-Churn | Predicted Churn |
|---|---:|---:|
| Actual Non-Churn | 16,049 | 2,951 |
| Actual Churn | 532 | 468 |

Note: The dataset is imbalanced, with 5% churn cases. Predictions are screening signals and should not be treated as definitive customer decisions.

## 7. MySQL Database
- Database: fintech_churn_db
- Table: customer_churn_data
- Database scripts are available in the sql folder.

## 8. Streamlit Dashboard
The dashboard contains Customer Analytics, Churn Prediction and Model Performance sections.

### Run the dashboard
Install dependencies:
```bash
pip install -r requirements.txt
```
Start the application from the project root:
```bash
streamlit run dashboard/app.py
```
The dashboard loads the CSV data and saved model from the project folders. MySQL credentials are not required to run it.

## 9. Project Folder Structure
```text
FinTech_Savings_Dormancy_Churn/
├── dashboard/app.py
├── data/
├── docs/
├── model/customer_churn_model.joblib
├── notebooks/01_Fintech_Data_Understanding.ipynb
├── sql/
├── requirements.txt
└── README.md
```

## 10. Future Enhancements
- Improve churn identification while balancing precision and recall.
- Explore additional algorithms and hyperparameter tuning.
- Incorporate customer activity data over time.
- Introduce model monitoring and periodic retraining.

## 11. Conclusion
This project demonstrates an end-to-end machine learning workflow for customer churn prediction, including data analysis, preprocessing, model development, MySQL storage and interactive dashboard development.