from pathlib import Path
import pandas as pd

files = [p for p in Path(".").rglob("*.csv")
         if p.is_file() and "superstore" in p.name.lower() and "clean" not in p.name.lower()]
if not files:
    raise SystemExit("No Superstore CSV file found. Copy it into the sales-dashboard folder.")
print("Reading:", files[0])

df = pd.read_csv(files[0], encoding="windows-1252")
df.columns = df.columns.str.lower().str.replace(" ", "_").str.replace("-", "_")
df["order_date"] = pd.to_datetime(df["order_date"], format="%m/%d/%Y")
df["ship_date"] = pd.to_datetime(df["ship_date"], format="%m/%d/%Y")
df["shipping_days"] = (df["ship_date"] - df["order_date"]).dt.days

print("Rows:", len(df))
print("Missing values:", df.isna().sum().sum())
print("Duplicate rows:", df.duplicated().sum())
df.to_csv("superstore_clean.csv", index=False)