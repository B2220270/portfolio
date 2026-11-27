# %%
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn import preprocessing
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
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=0)


# %%
print(len(x_train),len(y_train))


# %%
print(len(x_test),len(y_test))


# %%
ss=preprocessing.StandardScaler()
ss.fit(x_train,y_train)
x_train_standardization=ss.transform(x_train)
print(x_train_standardization)


# %%
model=LinearRegression()
model.fit(x_train,y_train)


# %%
print('決定係数',model.score(x_train,y_train))


# %%
ss.fit(x_test,y_test)
x_test_standardization=ss.transform(x_test)


# %%
print('決定係数',model.score(x_test,y_test))


# %%
model=LinearRegression()
model.fit(x,y)


# %%
print('偏回帰係数：',model.coef_)
print('切片：',model.intercept_)
