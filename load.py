from getpass import getpass
import pandas as pd
from sqlalchemy import create_engine, URL

url = URL.create("mysql+pymysql", username="root",
                 password=getpass("MySQL password: "),
                 host="localhost", database="superstore")

df = pd.read_csv("superstore_clean.csv", parse_dates=["order_date", "ship_date"])
df.to_sql("sales", create_engine(url), if_exists="replace", index=False)
print("Loaded", len(df), "rows")