# %%
import pandas as pd

data=pd.read_csv("chitose_and_sapporo.csv")

print(data.groupby("city").max())
print(data.groupby("city").min())
print(data.groupby("city").mean())
