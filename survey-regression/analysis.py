# %%
#ライブラリのインポート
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
#データの読み込み
df=pd.read_excel('アンケート結果（ダミー）.xlsx')
#dfを表示
df


# %%
#「年度」、「学生番号」を消去
df=df[['Q01_所属学部','Q02_学年','Q03_履修科目数','Q04_授業時間外学習時間','GPA','TOEIC','Q05_授業の理解度','Q06_授業の満足度','Q07_課題が多い','Q08_あなたの学生生活は充実していますか','Q09_教員とのコミュニケーション','Q10_他の学生とのコミュニケーション','Q11_図書館の設備','Q12_学内のICT環境について']]
#dfを表示
df


# %%
#データ型の確認
df.dtypes


# %%
#文字を消す
df['Q01_所属学部']=df['Q01_所属学部'].str[:1]
df['Q02_学年']=df['Q02_学年'].str.replace('年生','')
df['Q03_履修科目数']=df['Q03_履修科目数'].str.replace('科目','')
df['Q04_授業時間外学習時間']=df['Q04_授業時間外学習時間'].str[:1]
df['Q05_授業の理解度']=df['Q05_授業の理解度'].str[:1]
df['Q06_授業の満足度']=df['Q06_授業の満足度'].str[:1]
df['Q07_課題が多い']=df['Q07_課題が多い'].str[:1]
df['Q08_あなたの学生生活は充実していますか']=df['Q08_あなたの学生生活は充実していますか'].str[:1]
df['Q09_教員とのコミュニケーション']=df['Q09_教員とのコミュニケーション'].str[:1]
df['Q10_他の学生とのコミュニケーション']=df['Q10_他の学生とのコミュニケーション'].str[:1]
df['Q11_図書館の設備']=df['Q11_図書館の設備'].str[:1]
df['Q12_学内のICT環境について']=df['Q12_学内のICT環境について'].str[:1]
#dfを表示
df


# %%
#データ型の変換
df = df.assign(Q01_所属学部=pd.to_numeric(df.Q01_所属学部))
df = df.assign(Q02_学年=pd.to_numeric(df.Q02_学年))
df = df.assign(Q03_履修科目数=pd.to_numeric(df.Q03_履修科目数))
df = df.assign(Q04_授業時間外学習時間=pd.to_numeric(df.Q04_授業時間外学習時間))
df = df.assign(Q05_授業の理解度=pd.to_numeric(df.Q05_授業の理解度))
df = df.assign(Q06_授業の満足度=pd.to_numeric(df.Q06_授業の満足度))
df = df.assign(Q07_課題が多い=pd.to_numeric(df.Q07_課題が多い))
df = df.assign(Q08_あなたの学生生活は充実していますか=pd.to_numeric(df.Q08_あなたの学生生活は充実していますか))
df = df.assign(Q09_教員とのコミュニケーション=pd.to_numeric(df.Q09_教員とのコミュニケーション))
df = df.assign(Q10_他の学生とのコミュニケーション=pd.to_numeric(df.Q10_他の学生とのコミュニケーション))
df = df.assign(Q11_図書館の設備=pd.to_numeric(df.Q11_図書館の設備))
df = df.assign(Q12_学内のICT環境について=pd.to_numeric(df.Q12_学内のICT環境について))


# %%
#データ型の確認
df.dtypes


# %%
df.corr()


# %%
#ライブラリのインポート
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# 目的変数と説明変数を指定
x = df[['Q06_授業の満足度','Q07_課題が多い']]
y = df['Q05_授業の理解度']

# データを訓練データとテストデータに分ける
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.5, random_state=0)


# %%
#ライブラリのインポート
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
#ライブラリのインポート
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# 目的変数と説明変数を指定
x = df[['Q03_履修科目数','Q04_授業時間外学習時間']]
y = df['Q05_授業の理解度']

# データを訓練データとテストデータに分ける
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.5, random_state=0)


# %%
#ライブラリのインポート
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
