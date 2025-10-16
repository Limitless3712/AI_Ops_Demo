import pandas as pd, sqlite3

df = pd.read_csv("data/clean_metrics.csv")
con = sqlite3.connect("ai_ops.sqlite")
df.to_sql("clean_metrics", con, if_exists="replace", index=False)
con.close()
print("Wrote ai_ops.sqlite with table clean_metrics (replaced).")
