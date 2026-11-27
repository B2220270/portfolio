# %%
# データの加工・処理・分析ライブラリ
import numpy as np
import numpy.random as random
import scipy as sp
from pandas import Series, DataFrame
import pandas as pd

# 可視化ライブラリ
import matplotlib.pyplot as plt
import matplotlib as mpl
import seaborn as sns
# %matplotlib inline

# 機械学習ライブラリ
import sklearn

# 小数点第 3 位まで表示
# %precision 3


# %%
# コード1（模範解答は最下部）
# csv ファイルを pandas の DataFrame オブジェクト df として読み込み
df=pd.read_csv('autos_data.csv')


# %%
# コード2（模範解答は最下部）
# df を表示
df


# %%
# コード3（模範解答は最下部）
# 4 つのカラム「horsepower」、「width」、「height」、「price」以外を削除
df=df[['horsepower','width','height','price']]

# df を表示（確認）
df


# %%
# 各カラムに「?」が何個あるかカウント
df.isin(['?']).sum()


# %%
# 「?」がある行を削除
df = df.replace('?', np.nan).dropna()

# 各カラムに「?」が何個あるかカウント
df.isin(['?']).sum()


# %%
# df のデータ型の確認
df.dtypes


# %%
df = df.assign(price=pd.to_numeric(df.price))
df = df.assign(horsepower=pd.to_numeric(df.horsepower))


# %%
# コード4（模範解答は最下部）
# df のデータ型の確認
df.dtypes


# %%
# コード5（模範解答は最下部）
# 各カラム（列）同士の相関係数の計算
df.corr()


# %%
# 必要なライブラリのインポート
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# 目的変数に「price」、説明変数に「horsepower」、「width」、「height」を指定
x = df.drop('price', axis=1)
y = df['price']

# データを訓練データとテストデータに分ける
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.5, random_state=0)


# %%
# コード6（模範解答は最下部）
# データを標準化するライブラリのインポート
from sklearn import preprocessing

# x_train を標準化し x_train に格納
ss=preprocessing.StandardScaler()
ss.fit(x_train)
x_train=ss.transform(x_train)

# x_test を標準化し x_test に格納
ss.fit(x_test)
x_test=ss.transform(x_test)

# x_train を表示
x_train


# %%
# コード7（模範解答は最下部）
# モデルの初期化と学習
model=LinearRegression()
model.fit(x_train,y_train)


# %%
print('訓練データに対する決定係数：', model.score(x_train, y_train))
print('テストデータに対する決定係数：', model.score(x_test, y_test))


# %%
# 偏回帰係数
pd.Series(model.coef_, index=x.columns)


# %%
# 偏回帰係数（定数項、切片）
model.intercept_


# %%
import numpy as np
import numpy.random as random
import scipy as sp
from pandas import Series, DataFrame
import pandas as pd

import matplotlib.pyplot as plt
import matplotlib as mpl
import seaborn as sns
# %matplotlib inline

import sklearn

# %precision 3


# %%
df=pd.read_csv('autos_data.csv')
df=df[['width','engine_size','price']]
df=df.replace('?',np.nan).dropna()
df.dtypes


# %%
df=df.assign(price=pd.to_numeric(df.price))
df.dtypes


# %%
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

x=df.drop('price',axis=1)
y=df['price']
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.3,random_state=0)

from sklearn import preprocessing
ss=preprocessing.StandardScaler()
ss.fit(x_train)
x_train=ss.transform(x_train)

ss.fit(x_test)
x_test=ss.transform(x_test)

model=LinearRegression()
model.fit(x_train,y_train)

print('訓練データに対する決定係数：', model.score(x_train, y_train))
print('テストデータに対する決定係数：', model.score(x_test, y_test))


# %%
df=pd.read_csv('autos_data.csv')
df=df[['engine_size','price']]
df=df.replace('?',np.nan).dropna()
df.dtypes


# %%
df=df.assign(price=pd.to_numeric(df.price))
df.dtypes


# %%
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

x=df.drop('price',axis=1)
y=df['price']
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.3,random_state=0)

from sklearn import preprocessing
ss=preprocessing.StandardScaler()
ss.fit(x_train)
x_train=ss.transform(x_train)

ss.fit(x_test)
x_test=ss.transform(x_test)

model=LinearRegression()
model.fit(x_train,y_train)

print('訓練データに対する決定係数：', model.score(x_train, y_train))
print('テストデータに対する決定係数：', model.score(x_test, y_test))
