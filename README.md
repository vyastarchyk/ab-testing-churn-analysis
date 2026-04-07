# A/B Testing Simulation: Customer Churn Analysis

**Author:** Vya Starchyk 
**Date:** 4.1.2026  
**Role Target:** Entry-Level Data Analyst (Remote)  
**Tools:** Python (Pandas, NumPy, SciPy, Matplotlib, Seaborn), Jupyter Notebook, Git

---

## Project Overview

This project simulates a real-world A/B test analysis for a SaaS company experiencing customer churn. I designed an experiment to evaluate whether a discount offer reduces churn rates, analyzed the results using statistical testing, and delivered a business recommendation.

**Key Question:** Does a discount offer significantly reduce customer churn compared to no offer?

**Answer:** ✅ Yes – the treatment group showed a 30.4% relative reduction in churn (p < 0.000001).

---

## Repository Structure
project1-ab-testing/
├── README.md # This file – project overview
├── churn_analysis.ipynb # Full Jupyter notebook with analysis
├── report.md # Executive summary for stakeholders
├── requirements.txt # Python dependencies
├── data/
│ └── synthetic_churn.csv # Dataset (2,000 customers)
├── churn_by_group.png # Bar chart: churn by test group
├── churn_heatmap.png # Correlation heatmap
└── ab_test_summary.csv # Summary metrics export

---

## Dataset

**Source:** Synthetic data generated for portfolio purposes  
**Size:** 2,000 customers  
**Time Period:** Simulated 2024 customer activity

### Columns:

| Column | Description |
|--------|-------------|
| `customer_id` | Unique identifier |
| `join_date` | Signup date |
| `tenure_days` | Customer lifetime in days |
| `monthly_usage_hours` | Engagement metric |
| `plan_type` | Basic / Standard / Premium |
| `support_tickets` | Number of support requests |
| `ab_group` | 0=Control (no offer), 1=Treatment (discount offer) |
| `churn` | 1=Churned, 0=Active |
| `clv` | Customer Lifetime Value ($) |

---

## Methodology

### Step 1: Data Cleaning & Feature Engineering
- Validated missing values (none found)
- Created categories: usage tier, tenure tier, high-ticket flag

### Step 2: Exploratory Data Analysis
- Analyzed churn by plan type, usage, support tickets
- Identified key churn drivers

### Step 3: A/B Test Analysis
- **Control group (n=1,000):** No offer
- **Treatment group (n=1,000):** Discount offer
- **Statistical test:** Chi-square test for proportions
- **Significance threshold:** α = 0.05
- **Confidence interval:** 95% for difference in proportions

---

## Results

### Key Metrics

| Metric | Value |
|--------|-------|
| Overall churn rate | 31.9% |
| Control churn rate | 37.5% |
| Treatment churn rate | 26.1% |
| Relative reduction | 30.4% |
| P-value | 0.000000 |
| 95% CI for difference | [7.36%, 15.46%] |

### Statistical Conclusion

Since p < 0.05, we **reject the null hypothesis**. The discount offer causes a statistically significant reduction in churn.

### Churn Drivers (EDA Findings)

| Factor | Highest Risk Segment | Churn Rate |
|--------|---------------------|------------|
| Plan type | Basic | 52.3% |
| Usage | Less than 20 hours/month | 58.2% |
| Support | 3+ tickets | 65.4% |
| Tenure | Less than 90 days | 48.7% |

---

## Visualizations

### Churn Rate by A/B Test Group
![Churn by Group](churn_by_group.png)

### Correlation Heatmap
![Heatmap](churn_heatmap.png)

---

## Business Recommendation

✅ **Implement the discount offer** for at-risk customers with these criteria:
- Basic plan subscribers
- Monthly usage < 20 hours
- 2+ support tickets OR tenure < 90 days

**Expected Impact:** 30.4% reduction in churn among targeted segment.

---

## How to Reproduce This Project

### 1. Clone or download this repository

### 2. Install dependencies
pip install -r requirements.txt

###3. Run the Jupyter notebook
jupyter notebook churn_analysis.ipynb

### 4. Run all cells (Kernel → Restart & Run All)
Skills Demonstrated
Skill	How It's Shown
A/B testing	Hypothesis testing, p-values, confidence intervals
Python (Pandas)	Data cleaning, aggregation, feature engineering
Statistical analysis	Chi-square test, proportion comparison
Data visualization	Matplotlib, Seaborn (bar charts, heatmaps)
Business communication	Executive summary (report.md)
Remote-ready workflow	GitHub structure, documentation, reproducibility


### Future Improvements

    Add power analysis to determine optimal sample size

    Include cost-benefit analysis of discount offer

    Segment analysis by customer tier

    Add time-series analysis for retention curves
	

## Contact

**LinkedIn:** linkedin.com/in/vyastarchyk  
**GitHub:** github.com/vyastarchyk 

*Open to remote entry-level Data Analyst opportunities. Please connect on LinkedIn.*

### License

This project is for portfolio purposes only. Synthetic data – no real customer information.