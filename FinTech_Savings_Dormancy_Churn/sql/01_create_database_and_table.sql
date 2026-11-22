-- FinTech Customer Churn Project
-- Database and table creation

CREATE DATABASE IF NOT EXISTS fintech_churn_db;

USE fintech_churn_db;

CREATE TABLE IF NOT EXISTS customer_churn_data (
    customer_id VARCHAR(50) PRIMARY KEY,
    age FLOAT NULL,
    region VARCHAR(50),
    employment_type VARCHAR(50),
    annual_income_inr DOUBLE NULL,
    account_tenure_months INT,
    app_plan VARCHAR(30),
    risk_segment VARCHAR(30),
    monthly_transactions INT,
    monthly_spend_inr DOUBLE NULL,
    average_balance_inr DOUBLE NULL,
    failed_payments_6m FLOAT NULL,
    support_tickets_6m INT,
    days_since_last_login FLOAT NULL,
    has_savings_goal TINYINT,
    auto_save_enabled TINYINT,
    churn_90d TINYINT NOT NULL,
    login_999_flag TINYINT
);