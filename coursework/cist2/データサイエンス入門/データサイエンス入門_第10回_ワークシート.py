# %%
# 入力済みセル1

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
# 穴埋め用セル2（模範解答は最下部）
# adult.csv を pandas の DataFrame オブジェクト df として読み込み
df=pd.read_csv('adult.csv')


# %%
# 入力済みセル3
# df を表示
df


# %%
# 入力済みセル4
# データの欠損数を出力
print('データの欠損数：', df.isnull().sum().sum())


# %%
# 穴埋め用セル5（模範解答は最下部）
# 説明変数同士の相関係数の計算
df[['age','education_num','capital_gain','capital_loss']].corr()


# %%
# 入力済みセル6
# 必要なライブラリのインポート
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# 目的変数に「flg_50K」、説明変数に「age」、「education_num」、「capital_gain」、「capital_loss」を指定
x = df[['age', 'education_num', 'capital_gain', 'capital_loss']]
y = df['flg_50K']

# データを訓練データとテストデータに分ける
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.5, random_state=0)

# モデルの初期化と学習
model = LogisticRegression(penalty='none')
model.fit(x_train, y_train)

print('訓練データに対する正解率：', model.score(x_train, y_train))
print('テストデータに対する正解率：', model.score(x_test, y_test))
print('偏回帰係数：')
print(pd.Series(model.coef_[0], index=x.columns))


# %%
# 入力済みセル7
# adult.csv を pandas の DataFrame オブジェクト df として読み込み
df = pd.read_csv('adult.csv')

# 必要なライブラリのインポート
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# 目的変数に「flg_50K」、説明変数に「age」、「education_num」、「capital_gain」、「capital_loss」を指定
x = df[['age', 'education_num', 'capital_gain', 'capital_loss']]
y = df['flg_50K']

# データを訓練データとテストデータに分ける
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.5, random_state=0)

# 標準化ライブラリのインポート
from sklearn.preprocessing import StandardScaler

# 標準化処理
sc = StandardScaler()
sc.fit(x_train)
x_train_std = sc.transform(x_train)
x_test_std = sc.transform(x_test)

# モデルの初期化と学習
model = LogisticRegression(penalty='none')
model.fit(x_train_std, y_train)

print('訓練データに対する正解率：', model.score(x_train_std, y_train))
print('テストデータに対する正解率：', model.score(x_test_std, y_test))
print('偏回帰係数：')
print(pd.Series(model.coef_[0], index=x.columns))


# %%
# 自由記述用セル8
# セルは必要に応じて追加して下さい。
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

x = df[['age', 'education_num','sex', 'capital_gain', 'capital_loss','hours_per_week']]
y = df['flg_50K']

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.5, random_state=0)

from sklearn.preprocessing import StandardScaler

sc = StandardScaler()
sc.fit(x_train)
x_train_std = sc.transform(x_train)
x_test_std = sc.transform(x_test)

model = LogisticRegression(penalty='none')
model.fit(x_train, y_train)

print('訓練データに対する正解率：', model.score(x_train, y_train))
print('テストデータに対する正解率：', model.score(x_test, y_test))
print('偏回帰係数：')
print(pd.Series(model.coef_[0], index=x.columns))


# %%
# 自由記述用セル9
# 標準化関数
def standardization(df):
  import numpy as np
  a=np.mean(df,axis=0)
  b=np.sqrt(np.var(df,axis=0))
  df=(df-a)/b

  return df


# %%
# 自由記述用セル10
# セルは必要に応じて追加して下さい。
df=pd.read_csv('adult.csv')

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

x = df[['age', 'education_num','sex', 'capital_gain', 'capital_loss','hours_per_week']]
y = df['flg_50K']

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.5, random_state=0)

x_train_std=standardization(x_train)
x_test_std=standardization(x_test)

model=LogisticRegression(penalty='none')
model.fit(x_train_std,y_train)

print('訓練データに対する正解率：', model.score(x_train_std, y_train))
print('テストデータに対する正解率：', model.score(x_test_std, y_test))
print('偏回帰係数：')
print(pd.Series(model.coef_[0], index=x.columns))
