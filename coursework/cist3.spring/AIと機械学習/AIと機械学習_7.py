# %%
#ライブラリのインポート
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn import preprocessing

#csvファイルの読み込み
df = pd.read_csv('ice_data.csv')

#df


# %%
x = df[['temperature','wind_speed','rainfall']]
y = df['sales_volume']

#標準化
ss = preprocessing.StandardScaler()
ss.fit(x)
x_train = ss.transform(x)


# %%
#インスタンス作成
model = LinearRegression()

#学習開始
model.fit(x_train,y)

#評価
print('偏回帰係数:',model.coef_)
print('切片：',model.intercept_)


# %%
#予測
value_base = [[28.7,2.1,0],[25.2,9.4,0],[17.6,2.5,50.2]]
set_value = ss.transform(value_base)
print(set_value)
predict_value = model.predict(set_value)
print(predict_value)
