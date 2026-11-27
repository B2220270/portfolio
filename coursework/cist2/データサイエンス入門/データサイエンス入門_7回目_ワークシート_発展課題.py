# %%
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

df=pd.read_csv("health_data.csv")
x=df[['previous','calory','drinking']]
y=df['weight']

plt.scatter(df['previous'],y)
plt.show()
plt.scatter(df['calory'],y)
plt.show()
plt.scatter(df['drinking'],y)
