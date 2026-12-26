import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 5000
categories = ["Password / account", "Software bug", "Hardware", "Network / VPN",
              "Billing", "How-to / training", "Access request"]
category_probs = [0.18, 0.22, 0.10, 0.16, 0.08, 0.14, 0.12]
category = rng.choice(categories, n, p=category_probs)
base_hours = {"Password / account": 4, "Software bug": 26, "Hardware": 48,
              "Network / VPN": 18, "Billing": 12, "How-to / training": 8,
              "Access request": 10}
priority = rng.choice(["Low", "Medium", "High", "Critical"], n,
                      p=[0.30, 0.45, 0.20, 0.05])
priority_factor = {"Low": 1.6, "Medium": 1.0, "High": 0.55, "Critical": 0.3}
hours = np.array([rng.lognormal(np.log(base_hours[c] * priority_factor[p]), 0.65)
                  for c, p in zip(category, priority)])
sla = np.select([priority == "Critical", priority == "High", priority == "Medium"],
                [4, 12, 36], default=72)
created = pd.Timestamp("2026-07-01") + pd.to_timedelta(
    rng.integers(0, 180 * 24, n), unit="h")
kb_missing = np.where(
    (category == "How-to / training") | (category == "Password / account"),
    rng.random(n) < 0.45, rng.random(n) < 0.12)
csat = np.clip(np.round(5.1 - 1.4 * (hours > sla) - 0.012 * hours
                        + rng.normal(0, 0.55, n)), 1, 5)
channel = rng.choice(["Phone", "Email", "Chat"], n, p=[0.35, 0.40, 0.25])
reopened = rng.random(n) < np.where(hours > sla, 0.18, 0.06)

df = pd.DataFrame({
    "ticket_id": range(1, n + 1),
    "created_at": created,
    "category": category,
    "priority": priority,
    "channel": channel,
    "resolution_hours": np.round(hours, 2),
    "sla_hours": sla,
    "sla_breached": hours > sla,
    "reopened": reopened,
    "kb_article_missing": kb_missing,
    "csat": csat,
})
df.to_csv("data/tickets.csv", index=False)
print(df.shape)
print(df.head())
