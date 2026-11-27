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

# RandomState オブジェクトを作成
sample = np.random.RandomState(1)

# 2 行 2 列の行列と 2 行 200 列の行列をランダムに生成し、積の転置を pandas の DataFrame として data に代入
data = pd.DataFrame(np.dot(sample.rand(2, 2), sample.randn(2, 200)).T)


# %%
# 穴埋め用セル3（模範解答は最下部）

# 標準化ライブラリのインポート
from sklearn.preprocessing import StandardScaler

# data を標準化
sc = StandardScaler()
sc.fit(data)
data_std = pd.DataFrame(sc.transform(data))


# %%
# 穴埋め用セル4（模範解答は最下部）
data_std.corr()


# %%
# 入力済みセル5

# 散布図のプロット
plt.scatter(data_std[0], data_std[1])


# %%
# 入力済みセル6

# sklearn.decomposition モジュールの PCA クラスのインポート
from sklearn.decomposition import PCA

# 主成分分析
pca = PCA(n_components=2)
pca.fit(data_std)

# 分析結果を data_std_pca に代入
data_std_pca = pca.transform(data_std)


# %%
# 入力済みセル7

# 「explained_variance_」属性の確認
pca.explained_variance_


# %%
# 入力済みセル8

# 「components_」属性の確認
pca.components_


# %%
# 入力済みセル9

# 「explained_variance_ratio_」属性の確認
pca.explained_variance_ratio_


# %%
# 入力済みセル10

# パラメータ設定
arrowprops = dict(arrowstyle='->', linewidth=2, shrinkA=0, shrinkB=0)

# ベクトルを描くための関数
def draw_vector(v0, v1):
  plt.gca().annotate('', v1, v0, arrowprops=arrowprops)

# データをプロット
plt.scatter(data_std[0], data_std[1], alpha=0.5)

# 固有ベクトルを表示
for length, vector in zip(pca.explained_variance_, pca.components_):
  v = vector * 3 * np.sqrt(length)
  draw_vector(pca.mean_, pca.mean_ + v)

plt.axis('equal')


# %%
# 入力済みセル11

# sklearn.decomposition モジュールの PCA クラスのインポート
from sklearn.decomposition import PCA

# 主成分分析
pca = PCA(n_components=2)
pca.fit(data_std)

# 学習結果を (x, y) 平面上に変換
sub_df1 = pd.DataFrame([pca.components_[0][0] * data_std[0] + pca.components_[0][1] * data_std[1], pca.components_[1][0] * data_std[0] + pca.components_[1][1] * data_std[1]]).T
sub_df2 = pd.DataFrame([np.linalg.inv(pca.components_)[0][0] * sub_df1[0] + 0 * sub_df1[1], np.linalg.inv(pca.components_)[1][0] * sub_df1[0] + 0 * sub_df1[1]]).T

# データをプロット
plt.scatter(sub_df2[0], sub_df2[1])

# 固有ベクトルを表示
for length, vector in zip(pca.explained_variance_, pca.components_):
  v = vector * 3 * np.sqrt(length)
  draw_vector(pca.mean_, pca.mean_ + v)

plt.axis('equal')


# %%
# 入力済みセル12

# 乳がんのデータを読み込むためのインポート
from sklearn.datasets import load_breast_cancer

# 乳がんのデータを pandas の Dataframe オブジェクト df として読み込み
cancer = load_breast_cancer(as_frame=True)
df = cancer.data

# df を表示
df


# %%
# 自由記述用セル12

# 標準化ライブラリのインポート
from sklearn.preprocessing import StandardScaler

# data を標準化
sc = StandardScaler()
sc.fit(df)
df_std = pd.DataFrame(sc.transform(df))

df_std.corr()

# sklearn.decomposition モジュールの PCA クラスのインポート
from sklearn.decomposition import PCA

# 主成分分析
pca = PCA(n_components=2)
pca.fit(df_std)

df_std_pca = pca.transform(df_std)

# 「explained_variance_ratio_」属性の確認
pca.explained_variance_ratio_


# %%
# 自由記述用セル13
df_result=pd.concat([pd.DataFrame(df_std_pca),cancer.target],axis=1)

plt.scatter(df_result[0][df_result['target']==0],df_result[1][df_result['target']==0],color='red')
plt.scatter(df_result[0][df_result['target']==1],df_result[1][df_result['target']==1],color='blue')
