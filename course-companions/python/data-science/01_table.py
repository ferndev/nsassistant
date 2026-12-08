from io import StringIO
import pandas as pd

raw = """week,visitors,sold
1,80,32
2,100,40
3,90,36
4,120,48
5,110,44
6,130,52
7,125,
8,140,55
9,150,61
10,160,63
"""
records = pd.read_csv(StringIO(raw))
columns = ["visitors", "sold"]
for column in columns:
    records[column] = pd.to_numeric(records[column], errors="coerce")

valid = records[columns].notna().all(axis=1)
rejected = records.loc[~valid]
clean = records.loc[valid].sort_values("week").copy()
print(rejected[["week", "visitors", "sold"]])
print(clean.groupby(clean["visitors"] >= 120)["sold"].agg(["count", "mean"]))
