import pandas as pd 
df = pd.read_csv("data/raw/breaches.csv") 
print("Rows, columns:", df.shape)
print(df.columns.tolist())
print(df.head())
has_summary = df["description"].fillna("").str.strip() != ""
print("reports with a written summary:", has_summary.sum())
print ("Share with a summary:", round(has_summary.mean() * 100, 1), "%")
df["has_summary"] = has_summary
print("Share with a summary:", round(has_summary.mean() * 100, 1), "%")
df["has_summary"]= has_summary
print(df.groupby("status")["has_summary"].mean().round(3))
print(df["breach_type"].value_counts().head(10))