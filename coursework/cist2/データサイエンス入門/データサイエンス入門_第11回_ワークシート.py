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
# 入力済みセル2

# k-means法に関するライブラリのインポート
from sklearn.cluster import KMeans

# 訓練データ生成に関するライブラリのインポート
from sklearn.datasets import make_blobs

# サンプルデータの生成
x, _ = make_blobs(random_state=10) # 変数 x と _ に make_blobs の戻り値を代入しますが、_ は使用しません。

# グラフを描画
plt.scatter(x[:,0], x[:,1], color='black') # colorオプションで色を black に指定


# %%
# 入力済みセル3

# 初期化と学習
kmeans = KMeans(init='random', n_clusters=3) # n_lcustersオプションでクラスタ数を 3 に指定
kmeans.fit(x)

# kmeans.labels_ を表示
kmeans.labels_


# %%
# 入力済みセル4

# concat で x の値、y の値、クラスタ番号を結合
merge_data = pd.concat([pd.DataFrame(x[:, 0]), pd.DataFrame(x[:, 1]), pd.DataFrame(kmeans.labels_)], axis=1)

# merge_data のカラム名を設定
merge_data.columns = ['x', 'y', 'cluster']

# merge_dataを表示
merge_data


# %%
# 入力済みセル5

# クラスタリング結果の可視化
ax = None
colors = ['blue', 'red', 'green']
for i, data in merge_data.groupby('cluster'):
  ax = data.plot.scatter(x='x', y='y', color=colors[i], label=colors[i], ax=ax)


# %%
# 穴埋め用セル6（模範解答は最下部）

# exam.csv を pandas の DataFrame オブジェクト df として読み込み
df = pd.read_csv('exam.csv')


# %%
# 入力済みセル7

# df を表示
df


# %%
# 穴埋め用セル8（模範解答は最下部）

# データの欠損数を出力
print('データの欠損数:',df.isnull().sum().sum())


# %%
# 穴埋め用セル9（模範解答は最下部）

# 標準化ライブラリのインポート
from sklearn.preprocessing import StandardScaler

# 標準化処理
sc=StandardScaler()
sc.fit(df)
df_std=sc.transform(df)


# %%
# 入力済みセル10

# 初期化と学習
kmeans = KMeans(init='random', n_clusters=2, random_state=0) # n_lcustersオプションでクラスタ数を 3 に指定
kmeans.fit(df_std)


# %%
# 入力済みセル11

# 各データに対応するクラスタ番号を pandas の Series オブジェクトに変換
label = pd.Series(kmeans.labels_, name='cluster_number')

# 各クラスタに属するデータ件数を表示
print(label.value_counts(sort=False))

# 棒グラフを描画
ax = label.value_counts(sort=False).plot(kind='bar')
ax.set_xlabel('cluster number') # x 軸のラベルを設定
ax.set_ylabel('count') # y 軸のラベルを設定


# %%
# 入力済みセル12

dist_list=[]

for i in range(1,20):
  kmeans = KMeans(n_clusters=i, init='random', random_state=0)
  kmeans.fit(df_std)
  dist_list.append(kmeans.inertia_)

plt.plot(range(1, 20), dist_list, marker='+')


# %%
# 自由記述用セル13
kmeans = KMeans(init='random', n_clusters=3, random_state=0)
kmeans.fit(df_std)

label = pd.Series(kmeans.labels_, name='cluster_number')

print(label.value_counts(sort=False))

ax = label.value_counts(sort=False).plot(kind='bar')
ax.set_xlabel('cluster number')
ax.set_ylabel('count')


# %%
# 自由記述用セル14
df=pd.read_csv('exam.csv')

from sklearn.preprocessing import StandardScaler

sc=StandardScaler()
sc.fit(df)
df_std=sc.transform(df)

kmeans=KMeans(init='random',n_clusters=3,random_state=0)
kmeans.fit(df_std)

df['cluster_id']=kmeans.labels_
df


# %%
df[df['cluster_id']==0].describe()


# %%
df[df['cluster_id']==1].describe()


# %%
df[df['cluster_id']==2].describe()
