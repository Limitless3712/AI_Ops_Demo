import pandas as pd
rows = [
    {"date":"2025-10-12","incidents":3,"mttr_min":45,"decision_latency_min":12},
    {"date":"2025-10-13","incidents":2,"mttr_min":30,"decision_latency_min":9},
    {"date":"2025-10-14","incidents":4,"mttr_min":55,"decision_latency_min":15},
]
df = pd.DataFrame(rows)
df["avg_minutes"] = ((df["mttr_min"] + df["decision_latency_min"]) // 2).astype(int)
df.to_csv("data/clean_metrics.csv", index=False)
print("Wrote data/clean_metrics.csv", len(df), "rows")
