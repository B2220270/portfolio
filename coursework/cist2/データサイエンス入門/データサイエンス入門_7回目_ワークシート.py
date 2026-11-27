# %%
import pandas as pd
from sklearn.linear_model import LinearRegression


# %%
data=pd.read_csv('health_data.csv')
df=pd.DataFrame(data)


# %%
print(df)


# %%
x=df[['previous','calory','drinking']]
y=df['weight']


# %%
x.corr()


# %%
from sklearn.linear_model import LinearRegression
model=LinearRegression()
model.fit(x,y)


# %%
print('決定係数：',model.score(x,y))


# %%
print('偏回帰係数：',model.coef_)
print('切片：',model.intercept_)
