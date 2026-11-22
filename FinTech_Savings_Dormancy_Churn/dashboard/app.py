
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Fintech Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent

# --------------------------------------------------
# LOAD DATA AND MODEL
# --------------------------------------------------

@st.cache_data
def load_data():
    return pd.read_csv(BASE_DIR / "data" / "customer_churn_dashboard_data.csv")

@st.cache_resource
def load_model():
    return joblib.load(BASE_DIR / "model" / "customer_churn_model.joblib")

df = load_data()
model_artifact = load_model()

preprocessor = model_artifact["preprocessor"]
model = model_artifact["model"]
threshold = model_artifact["threshold"]
feature_columns = model_artifact["feature_columns"]

# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("Fintech Churn Analytics")

page = st.sidebar.radio(
    "Select Section",
    ["Customer Analytics", "Churn Prediction", "Model Performance"]
)

# --------------------------------------------------
# PAGE 1: CUSTOMER ANALYTICS
# --------------------------------------------------

if page == "Customer Analytics":

    st.title("Fintech Customer Churn Dashboard")
    st.caption("Customer Savings and Dormancy Analysis")

    st.sidebar.header("Dashboard Filters")

    regions = ["All"] + sorted(df["region"].dropna().unique().tolist())
    selected_region = st.sidebar.selectbox("Select Region", regions)

    plans = ["All"] + sorted(df["app_plan"].dropna().unique().tolist())
    selected_plan = st.sidebar.selectbox("Select App Plan", plans)

    filtered_df = df.copy()

    if selected_region != "All":
        filtered_df = filtered_df[filtered_df["region"] == selected_region]

    if selected_plan != "All":
        filtered_df = filtered_df[filtered_df["app_plan"] == selected_plan]

    st.subheader("Customer Overview")

    total_customers = len(filtered_df)
    churned_customers = int(filtered_df["churn_90d"].sum())
    churn_rate = churned_customers / total_customers * 100 if total_customers else 0

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Customers", f"{total_customers:,}")
    col2.metric("Churned Customers", f"{churned_customers:,}")
    col3.metric("Churn Rate", f"{churn_rate:.2f}%")

    st.subheader("Churn Distribution")

    churn_counts = filtered_df["churn_90d"].value_counts().reindex([0, 1], fill_value=0)
    churn_counts.index = ["Non-Churn", "Churn"]

    st.bar_chart(churn_counts)

    st.subheader("Churn by Region")

    region_churn = (
        filtered_df.groupby("region")["churn_90d"]
        .mean().mul(100)
        .reset_index(name="Churn Rate (%)")
    )

    st.bar_chart(region_churn.set_index("region"))

    st.subheader("Churn by Account Tenure")

    tenure_df = filtered_df.copy()

    tenure_df["tenure_group"] = pd.cut(
        tenure_df["account_tenure_months"],
        bins=[0, 12, 24, 48, 72],
        labels=["New (1-12)", "Early (13-24)",
                "Established (25-48)", "Long-term (49-72)"]
    )

    tenure_churn = (
        tenure_df.groupby("tenure_group", observed=False)["churn_90d"]
        .mean().mul(100)
        .reset_index(name="Churn Rate (%)")
    )

    st.bar_chart(tenure_churn.set_index("tenure_group"))

    st.subheader("Customer Data Preview")
    st.dataframe(filtered_df.head(20), use_container_width=True)

# --------------------------------------------------
# PAGE 2: INDIVIDUAL CUSTOMER CHURN PREDICTION
# --------------------------------------------------

elif page == "Churn Prediction":

    st.title("Individual Customer Churn Prediction")

    st.write(
        "Enter customer information to estimate the probability "
        "of churn within the next 90 days."
    )

    with st.form("customer_prediction_form"):

        st.subheader("Customer Profile")

        col1, col2, col3 = st.columns(3)

        with col1:
            age = st.number_input("Age", min_value=18, max_value=100, value=35)
            region = st.selectbox("Region", ["Metro", "Rural", "Tier 1", "Tier 2"])
            employment_type = st.selectbox(
                "Employment Type",
                ["Salaried", "Self-employed", "Gig/Contract",
                 "Unemployed", "Student", "Unknown"]
            )
            annual_income_inr = st.number_input(
                "Annual Income (INR)", min_value=0.0, value=50000.0
            )
            account_tenure_months = st.number_input(
                "Account Tenure (Months)", min_value=1, max_value=72, value=24
            )

        with col2:
            app_plan = st.selectbox("App Plan", ["Basic", "Plus", "Premium"])
            monthly_transactions = st.number_input(
                "Monthly Transactions", min_value=0, value=7
            )
            monthly_spend_inr = st.number_input(
                "Monthly Spend (INR)", min_value=0.0, value=700.0
            )
            average_balance_inr = st.number_input(
                "Average Balance (INR)", min_value=0.0, value=7500.0
            )
            failed_payments_6m = st.number_input(
                "Failed Payments (Last 6 Months)", min_value=0, value=0
            )

        with col3:
            support_tickets_6m = st.number_input(
                "Support Tickets (Last 6 Months)", min_value=0, value=0
            )
            days_since_last_login = st.number_input(
                "Days Since Last Login", min_value=0, value=7
            )

            has_savings_goal = st.selectbox(
                "Has Savings Goal?", [0, 1],
                format_func=lambda x: "Yes" if x == 1 else "No"
            )

            auto_save_enabled = st.selectbox(
                "Auto Save Enabled?", [0, 1],
                format_func=lambda x: "Yes" if x == 1 else "No"
            )

            login_999_flag = 0

        submitted = st.form_submit_button("Predict Churn")

    if submitted:

        customer_input = pd.DataFrame([{
            "age": age,
            "region": region,
            "employment_type": employment_type,
            "annual_income_inr": annual_income_inr,
            "account_tenure_months": account_tenure_months,
            "app_plan": app_plan,
            "monthly_transactions": monthly_transactions,
            "monthly_spend_inr": monthly_spend_inr,
            "average_balance_inr": average_balance_inr,
            "failed_payments_6m": failed_payments_6m,
            "support_tickets_6m": support_tickets_6m,
            "days_since_last_login": days_since_last_login,
            "has_savings_goal": has_savings_goal,
            "auto_save_enabled": auto_save_enabled,
            "login_999_flag": login_999_flag
        }])

        customer_input = customer_input[feature_columns]

        processed_input = preprocessor.transform(customer_input)

        churn_probability = model.predict_proba(processed_input)[0][1]

        prediction = int(churn_probability >= threshold)

        st.subheader("Prediction Result")

        st.metric(
            "Predicted Churn Probability",
            f"{churn_probability * 100:.2f}%"
        )

        st.progress(float(churn_probability))

        st.write(f"Classification threshold: {threshold:.2f}")

        if prediction == 1:
            st.error("High Churn Risk: Customer is classified as likely to churn.")
        else:
            st.success("Lower Churn Risk: Customer is classified as unlikely to churn.")

        st.caption(
            "This is a model-based estimate, not a certainty. "
            "Predictions depend on the input information and the model's "
            "validation-selected threshold."
        )


# --------------------------------------------------
# PAGE 3: MODEL PERFORMANCE
# --------------------------------------------------

elif page == "Model Performance":

    st.title("Machine Learning Model Performance")
    st.caption("Logistic Regression - Final Test Set Evaluation")

    st.subheader("Evaluation Metrics")

    st.info(
        "The following results are from the untouched final test dataset "
        "containing 20,000 customer records."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Accuracy", "82.58%")
    col2.metric("Precision", "13.69%")
    col3.metric("Recall", "46.80%")

    col4, col5, col6 = st.columns(3)

    col4.metric("F1 Score", "21.18%")
    col5.metric("ROC-AUC", "0.7391")
    col6.metric("Average Precision", "0.1820")

    st.divider()

    st.subheader("Confusion Matrix")

    confusion_matrix_df = pd.DataFrame(
        [[16049, 2951], [532, 468]],
        index=["Actual Non-Churn", "Actual Churn"],
        columns=["Predicted Non-Churn", "Predicted Churn"]
    )

    st.dataframe(
        confusion_matrix_df,
        use_container_width=True
    )

    st.caption(
        "Classification threshold: 0.60"
    )

    st.divider()

    st.subheader("Model Interpretation")

    st.markdown("""
    **Key observations:**

    - The model correctly identifies 468 out of 1,000 actual churn customers.
    - Recall is 46.80%, meaning the model identifies approximately 47% of actual churn cases.
    - Precision is 13.69%, indicating that many customers flagged as potential churners do not actually churn.
    - ROC-AUC of 0.7391 indicates a moderate ability to distinguish between churn and non-churn customers.

    **Business implication:**

    The model can support customer-retention analysis by identifying
    potential churn customers. However, predictions should be used
    as decision-support inputs rather than automatic customer decisions.
    """)

    st.caption(
        "Model: Logistic Regression | Evaluation dataset: 20,000 records | "
        "Selected threshold: 0.60"
    )
