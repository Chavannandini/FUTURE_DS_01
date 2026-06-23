# FUTURE_DS_01 — Business Sales Performance Analytics

**Future Interns | Data Science & Analytics Internship**

---

## 📌 Task Overview

Analyze business sales data to identify revenue trends, top-selling products, high-value categories, and regional performance. Deliver a client-ready dashboard with clear insights and actionable recommendations.

---

## 📂 Repository Structure

```
FUTURE_DS_01/
├── README.md                        # This file
├── sales_data.csv                   # Dataset (1,000 transactions, Jan–Dec 2024)
├── FUTURE_DS_01_analysis.py         # Full Python analysis script
├── FUTURE_DS_01_dashboard.html      # Interactive HTML dashboard
├── FUTURE_DS_01_charts.png          # Static chart summary (matplotlib)
└── generate_data.py                 # Dataset generation script
```

---

## 📊 Dataset Description

| Column | Description |
|---|---|
| Date | Transaction date (2024) |
| Region | North / South / East / West / Central |
| Category | Product category (7 categories) |
| Product | Product name (35 unique products) |
| Unit_Price | Price per unit (₹) |
| Quantity | Units ordered |
| Discount | Discount applied (0–20%) |
| Revenue | Final revenue after discount |
| Customer_ID | Unique customer identifier |
| Quarter | Q1–Q4 |

---

## 🔑 Key Findings

### KPIs
| Metric | Value |
|---|---|
| Total Revenue | ₹11,24,113.50 |
| Total Orders | 1,000 |
| Avg Order Value | ₹1,124.11 |
| Total Units Sold | 5,101 |
| Unique Customers | 939 |

### Top Revenue Drivers
1. **Electronics** — ₹7.94L (70.67% of revenue)
2. **Smart Watch** — ₹1.80L (top product)
3. **West Region** — ₹2.70L (23.98% share)
4. **Q4** — ₹3.45L (30.7% of annual revenue)

---

## 💡 Actionable Recommendations

1. **Scale Electronics** — Expand product line, launch bundles (Watch + Earbuds), increase Q4 inventory
2. **Boost Central Region** — Targeted marketing campaigns; only 11.7% share vs West's 24%
3. **Smooth Q1–Q3** — Mid-year flash sales and loyalty events to reduce Q4 over-dependence
4. **Grow Low-Rev Categories** — Books & Food & Beverage < 2.5% combined; cross-sell from Electronics
5. **Personalise Discounts** — 60% of orders carry discounts; shift to LTV-based targeting
6. **Launch Loyalty Programme** — 939 unique customers; tiered rewards can drive 20–30% repeat revenue

---

## 🛠 Tools Used

- **Python** — pandas, numpy, matplotlib
- **HTML/CSS/JS** — Interactive dashboard with Chart.js

---

## 🚀 How to Run

```bash
# Install dependencies
pip install pandas numpy matplotlib

# Generate dataset
python generate_data.py

# Run full analysis
python FUTURE_DS_01_analysis.py

# Open dashboard
open FUTURE_DS_01_dashboard.html
```

---

*Submitted as part of Future Interns Data Science & Analytics Internship — Track Code: DS*
