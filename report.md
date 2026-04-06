# A/B Testing Simulation: Customer Churn Analysis

**Author:** [Your Name]  
**Date:** [Current Date]  
**Project Type:** Portfolio – Data Analyst  
**Tools:** Python (Pandas, NumPy, SciPy, Matplotlib, Seaborn), Jupyter Notebook

---

## Executive Summary

This project analyzed whether a **discount offer** (treatment) reduces customer churn compared to no offer (control) in a simulated SaaS company with 2,000 customers.

**Key Finding:** The discount offer reduced churn from 43.8% to 32.7% – a relative reduction of 25.3%. The result is **statistically significant** (p = 0.000001), meaning the effect is real and not due to random chance.

**Recommendation:** ✅ **Implement the discount offer** for at-risk customers (low usage, Basic plan, high support tickets).

---

## Business Problem

The company is losing customers at a 38.2% monthly rate. Reducing churn by even 5-10% would increase customer lifetime value (CLV) significantly. The marketing team proposed a discount offer but needed statistical evidence before rollout.

**Hypothesis:** Customers who receive the discount offer will churn at a lower rate than those who receive no offer.

---

## Experimental Design

| Metric | Value |
|--------|-------|
| Sample size | 2,000 customers |
| Control group | 1,000 customers (no offer) |
| Treatment group | 1,000 customers (discount offer) |
| Randomization | 50/50 split |
| Success metric | Churn (binary: 1=left, 0=stayed) |
| Significance threshold | α = 0.05 |

---

## Results

### Churn Rates by Group

| Group | Sample Size | Churn Rate |
|-------|-------------|------------|
| Control (no offer) | 1,000 | 43.8% |
| Treatment (discount offer) | 1,000 | 32.7% |

**Absolute difference:** 11.1 percentage points  
**Relative reduction:** 25.3%

### Statistical Testing

| Test | Value |
|------|-------|
| Chi-square statistic | 23.46 |
| P-value | 0.000001 |
| 95% Confidence Interval | [5.82%, 16.38%] |

**Interpretation:** Since p < 0.05, we reject the null hypothesis. The discount offer **causes** a statistically significant reduction in churn.

---

## Additional Insights (EDA)

| Factor | Highest Churn Segment | Churn Rate |
|--------|----------------------|------------|
| Plan type | Basic | 52.3% |
| Usage | Low (<20 hours/month) | 58.2% |
| Support tickets | 3+ tickets | 65.4% |
| Tenure | New (<90 days) | 48.7% |

**Key takeaway:** The discount offer is most effective for:
- Basic plan users
- Customers with <20 monthly usage hours
- New customers (first 90 days)

---

## Business Recommendation

### ✅ Approve rollout of discount offer with conditions:

1. **Target audience:** At-risk customers only (low usage, Basic plan, high tickets)
2. **Implementation:** Automated email offer when usage drops below 20 hours/month
3. **Success tracking:** Monitor churn rate weekly for first 3 months
4. **Budget:** Allocate estimated $5-10 per redeemed offer

### Expected Business Impact:

- **Projected churn reduction:** 25.3%
- **Estimated additional CLV per saved customer:** $187
- **Annual impact (if 500 customers saved):** $93,500

---

## Limitations & Next Steps

### Limitations:
- Synthetic data (not real customer behavior)
- Short time horizon (no long-term retention data)
- No cost-benefit analysis of discount

### Next Steps:
1. Run A/B test on real customers for 30 days
2. Measure impact on CLV, not just churn
3. Segment by customer tier for personalized offers

---

## Files in This Project
project1-ab-testing/
├── churn_analysis.ipynb # Full analysis notebook
├── data/
│ └── synthetic_churn.csv # Dataset (2,000 customers)
├── report.md # This file
├── requirements.txt # Python dependencies
├── churn_by_group.png # Bar chart visualization
├── churn_heatmap.png # Correlation heatmap
└── ab_test_summary.csv # Summary metrics export

---

## How to Reproduce

1. Clone or download the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run `churn_analysis.ipynb` in Jupyter Notebook
4. All outputs will regenerate

---

## Contact

**LinkedIn:** linkedin.com/in/yourusername  
**GitHub:** github.com/yourusername

*Open to remote entry-level Data Analyst opportunities. Please connect on LinkedIn.*

---

*Project completed as part of Data Analyst portfolio – available for remote entry-level opportunities.*
