import pandas as pd
import numpy as np

# Set seed for reproducibility
np.random.seed(42)

# Number of samples
N = 10_000

# -----------------------------
# 1. Generate Affiliate Campaign Data
# -----------------------------
affiliate_data = pd.DataFrame({
    "campaign_id": [f"AF{100000+i}" for i in range(N)],
    "channel": np.random.choice(["Facebook", "TikTok", "Instagram", "YouTube", "Zalo"], size=N),
    "influencer_tier": np.random.choice(["Nano", "Micro", "Macro", "Top"], size=N, p=[0.4, 0.3, 0.2, 0.1]),
    "clicks": np.random.poisson(lam=300, size=N),
    "conversions": np.random.poisson(lam=25, size=N),
    "cpa_cost": np.round(np.random.uniform(10000, 100000, size=N), -3),
    "date": np.random.choice(pd.date_range(start="2024-01-01", end="2024-12-31"), size=N)
})
affiliate_data["conversion_rate"] = (affiliate_data["conversions"] / affiliate_data["clicks"]).round(3)

# -----------------------------
# 2. Generate E-commerce Platform Performance Data
# -----------------------------
platform_data = pd.DataFrame({
    "platform": np.random.choice(["Shopee", "Tiki", "Lazada"], size=N),
    "date": np.random.choice(pd.date_range(start="2024-01-01", end="2024-12-31"), size=N),
    "sessions": np.random.poisson(lam=10000, size=N),
    "orders": np.random.poisson(lam=1200, size=N),
    "gmv": np.round(np.random.uniform(100_000_000, 1_000_000_000, size=N), -5),
    "ad_spend": np.round(np.random.uniform(10_000_000, 100_000_000, size=N), -4)
})
platform_data["conversion_rate"] = (platform_data["orders"] / platform_data["sessions"]).round(3)
platform_data["roi"] = (platform_data["gmv"] / platform_data["ad_spend"]).round(2)

# -----------------------------
# 3. Save to CSV
# -----------------------------
affiliate_data.to_csv(r"C:\Users\phuoc\Ecommerce_Social_Commerce_Analytics_Suite\data\affiliate_campaign_data.csv", index=False)
platform_data.to_csv(r"C:\Users\phuoc\Ecommerce_Social_Commerce_Analytics_Suite\data\ecommerce_platform_data.csv", index=False)

print("✅ Generated 10,000 rows for each dataset and saved to /data.")
