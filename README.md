# 📊 Influencer Marketing Campaign Analysis

This project provides an end-to-end analysis of an influencer marketing campaign, with a focus on conversion performance, cost-efficiency, and influencer tier segmentation.

---

## 🚀 Project Overview

The notebook walks through 5 key parts:

1. **Campaign Overview**: Understand general performance KPIs like conversion rate, CPA, and cost spread.
2. **Influencer Tier Distribution**: Explore how influencer type (Nano, Micro, Macro, Top) contributes to conversions and volume.
3. **Cost-Effectiveness (CPA)**: Identify which tiers offer the most efficient cost-per-conversion.
4. **Conversion Rate Distribution**: Visualize overall campaign stability and spread using a histogram.
5. **Tier-Based Performance**: Compare each tier based on both CR and CPA to support strategic recommendations.

---

## 🔍 Key Insights

- **Macro influencers** strike the best balance between conversion rate and cost.
- **Micro-tier** drives high volume while remaining cost-effective.
- **Top-tier** influencers show lower efficiency in both CR and CPA.
- Conversion rates are stable and normally distributed, centering around **8.3%**.

---

## 📁 Folder Structure

```bash
influencer-campaign-analysis/
├── data/
│   ├── affiliate_campaign_data.csv
│   └── ecommerce_platform_data.csv     
├── notebooks/
│   ├── 01_affiliate_analysis.ipynb
│   ├── 02_platform_comparison.ipynb
│   └── 03_report_dashboard.ipynb                   
├── reports    
│   ├── charts
│   └── csv
├── scripts    
│   └── mock_data_generator.py
├── requirements.txt               
├── README.md                      
└── .gitignore                      
````

---

## 🛠️ Installation

```bash
# Create virtual environment (optional)
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt

# Launch notebook
jupyter notebook campaign_analysis.ipynb
```

---

## 📌 Author & Notes

* Built as part of a strategic portfolio in **Marketing/Data Analytics**.
* Notebook is modular and extendable to real campaign data.