import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set random seed for reproducibility
np.random.seed(42)

# Number of customers
n_customers = 2000

# Generate synthetic customer data
customer_ids = range(1, n_customers + 1)
tenure_days = np.random.randint(7, 730, n_customers)  # 1 week to 2 years
monthly_usage_hours = np.random.gamma(shape=2, scale=10, size=n_customers).astype(int)
monthly_usage_hours = np.clip(monthly_usage_hours, 5, 80)  # between 5-80 hours

# Plan types
plan_types = np.random.choice(['Basic', 'Standard', 'Premium'], n_customers, p=[0.5, 0.35, 0.15])

# Customer support tickets
support_tickets = np.random.poisson(lam=1.5, size=n_customers)
support_tickets = np.clip(support_tickets, 0, 8)

# A/B test group assignment (0 = control, 1 = treatment - gets discount offer)
ab_group = np.random.choice([0, 1], n_customers, p=[0.5, 0.5])

# Churn flag (1 = churned, 0 = stayed)
# Logic: higher churn probability for: low usage, Basic plan, many tickets, low tenure, control group
churn_probability = (
    0.1 +  # base
    (monthly_usage_hours < 20) * 0.25 +
    (plan_types == 'Basic') * 0.20 +
    (support_tickets > 3) * 0.20 +
    (tenure_days < 90) * 0.15 -
    (ab_group == 1) * 0.12  # treatment group reduces churn by 12%
)
churn_probability = np.clip(churn_probability, 0, 0.9)
churn = np.random.binomial(1, churn_probability, n_customers)

# Calculate Customer Lifetime Value (CLV) - higher for non-churned, premium, high usage
clv = np.where(
    churn == 1,
    np.random.uniform(50, 300, n_customers),  # low CLV for churned
    np.random.uniform(300, 1200, n_customers)  # high CLV for active
)
clv = clv.astype(int)

# Join date (random date in 2024)
start_date = datetime(2024, 1, 1)
end_date = datetime(2024, 12, 31)
join_dates = [start_date + timedelta(days=np.random.randint(0, 365)) for _ in range(n_customers)]

# Create DataFrame
df = pd.DataFrame({
    'customer_id': customer_ids,
    'join_date': join_dates,
    'tenure_days': tenure_days,
    'monthly_usage_hours': monthly_usage_hours,
    'plan_type': plan_types,
    'support_tickets': support_tickets,
    'ab_group': ab_group,
    'churn': churn,
    'clv': clv
})

# Map ab_group to readable names
df['ab_group_name'] = df['ab_group'].map({0: 'Control (no offer)', 1: 'Treatment (discount offer)'})

# Save to CSV
df.to_csv('data/synthetic_churn.csv', index=False)

# Print summary
print(f"✅ Dataset created: {n_customers} customers")
print(f"📊 Overall churn rate: {df['churn'].mean()*100:.1f}%")
print(f"📊 Control group churn rate: {df[df['ab_group']==0]['churn'].mean()*100:.1f}%")
print(f"📊 Treatment group churn rate: {df[df['ab_group']==1]['churn'].mean()*100:.1f}%")
print(f"💾 Saved to: data/synthetic_churn.csv")