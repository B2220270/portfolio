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
from sklearn.cluster import KMeans
 # まず，サンプルデータを作成して実行する
# make_blobs: クラスタリング用のサンプルデータを生成
from sklearn.datasets import make_blobs
X, _ = make_blobs(random_state=4)
 # make_blobsは各点の座標(Xに代入)に加え，ラベルも返すが，ここでは使わないので，
# 「 _ 」で受けた
plt.scatter(X[:,0],X[:,1],color='black')
 # ランダムに選ばれたいくつかの点を中心に100個の点をばらまく


# %%
# k-meansではクラスタの数ｋは事前に決める（どう決めるかの一つの方法は後述）
# 最初に３(=k)個の重心点をランダムに作り，クラスタ１，２，３とラベルを付す
kmeans = KMeans(init='random',n_clusters=3)
 # 他の点に，そこから最も近い重心点のラベルを付けて，３つのクラスタに分類する
# 各クラスタの重心を計算し，計算を繰りかえす
# 一定数の繰り返しに達するか，重心の移動が一定の距離以下になったら終了する
kmeans.fit(X)
 # クラスタのラベル(番号)を予測して返す
y_pred = kmeans.predict(X)
 # 以降も含めて，Warningは今日は気にしないでよい．


# %%
# データを横につなげる
merge_data = pd.concat([pd.DataFrame(X[:,0]), pd.DataFrame(X[:,1]),pd.DataFrame(y_pred)], axis=1)
 # 列名をつける：ｘ軸 fea1ture1, y軸 feature2，クラスタ版棒 cluster
merge_data.columns = ['feature1','feature2','cluster']
ax = None
colors = ['blue','red','green']
for i, data in merge_data.groupby('cluster'):
 ax = data.plot.scatter(x='feature1', y='feature2', color=colors[i], \
 label=f'cluster(i)', ax=ax)


# %%
# 実際のデータに試してみる
import requests, zipfile
import io
 # 銀行データ
# 顧客の情報＋キャンペーンの実施状況＋定期預金口座開設の有無など
# どんなタイプの顧客がいるかを知るためにクラスタリングする
zip_file_url = 'http://archive.ics.uci.edu/ml/machine-learning-databases/00222/bank.zip'
r = requests.get(zip_file_url, stream = True)
z = zipfile.ZipFile(io.BytesIO(r.content))
z.extractall()


# %%
# 最初の10データを見る
bank = pd.read_csv('bank-full.csv', sep=';')
bank.head(10)


# %%
print('データ形式（X,y):{}'.format(bank.shape))
print('欠損データ数:{}'.format(bank.isnull().sum().sum()))


# %%
from sklearn.preprocessing import StandardScaler
 # 例題なので簡単のため，次の４つの列を使う：年齢，年間平均残高，
#   今回のキャンペーンコンタクト回数，以前のキャンペーンコンタクト回数
bank_sub = bank[['age','balance','campaign','previous']]
 # データの標準化
sc = StandardScaler()
sc.fit(bank_sub)
bank_sub_std = sc.transform(bank_sub)
bank_sub.info()


# %%
 # k-meansによる分析
kmeans = KMeans(init='random', n_clusters=6, random_state=0)
kmeans.fit(bank_sub_std)
 # クラスタ番号をSeriesに変換
labels = pd.Series(kmeans.labels_, name='cluster_number')
 # 各クラスタ番号に属する件数を表示し，グラフを描画
print(labels.value_counts(sort=True))
ax = labels.value_counts(sort=True).plot(kind='bar')
ax.set_xlabel('cluster number')
ax.set_ylabel('count')
 # 結果の分析は以下の(4)で行う


# %%
# サンプルデータに対して，クラスタ数を変化させて結果を表示
dist_list = []
for i in range(1,20):
 kmeans = KMeans(n_clusters=i, init='random', random_state=0)
 kmeans.fit(X)
 dist_list.append(kmeans.inertia_)
plt.plot(range(1,20), dist_list, marker='+')
plt.xlabel('Number of clusters')
plt.ylabel('Distortion')


# %%
bank_with_cluster = pd.concat([bank, labels], axis=1)
bank_with_cluster.head(10)
 # 資料では見えないが，皆さんの実行結果では一番右側に追加されてい


# %%
# クラスタごとの年齢層を確認
bins = [15,20,25,30,35,40,45,50,55,60,65,100]
qcut_age = pd.cut(bank_with_cluster.age, bins, right=False)
df = pd.concat([bank_with_cluster.cluster_number, qcut_age], axis=1)
cross_cluster_age = \
df.groupby(['cluster_number', 'age']).size().unstack().fillna(0)
cross_cluster_age


# %%
hist_age = pd.value_counts(qcut_age)
hist_age


# %%
sns.heatmap(cross_cluster_age.apply(lambda x : x/x.sum(), axis=1), cmap='Blues')


# %%
cross_cluster_job = \
bank_with_cluster.groupby(['cluster_number','job']).size().unstack().fillna(0)
cross_cluster_job


# %%
sns.heatmap(cross_cluster_job.apply(lambda x : x/x.sum(), axis=1), cmap = 'Reds')


# %%
#サンプルデータの生成と表示
from sklearn.preprocessing import StandardScaler
sample = np.random.RandomState(4)
X = np.dot(sample.rand(2,2), sample.randn(2,200)).T
sc = StandardScaler()
X_std = sc.fit_transform(X)
print('相関係数: {:.3f}'.format(sp.stats.pearsonr(X_std[:,0], X_std[:,1])[0]))
plt.scatter(X_std[:,0],X_std[:,1])
# 本来は多次元のデータを主要な次元に圧縮するが，今回はサンプルなので，２次元で
# 作って２次元で分析する


# %%
# 主成分分析の実行
from sklearn.decomposition import PCA
pca = PCA(n_components = 2)
pca.fit(X_std)


# %%
 # 固有ベクトル：PCAで発見された新たな軸の向き
print(pca.components_)


# %%
print('各主成分の分散:{}'.format(pca.explained_variance_))


# %%
print('各主成分の分散割合:{}'.format(pca.explained_variance_ratio_))


# %%
 # 以上の結果の図示
arrowprops = dict(arrowstyle='->',linewidth=2,shrinkA=0, shrinkB=0)
def draw_vector(v0, v1):
  plt.gca().annotate('', v1, v0, arrowprops=arrowprops)
plt.scatter(X_std[:,0], X_std[:,1], alpha=0.2)
for length, vector in zip(pca.explained_variance_, pca.components_):
  v = vector * 3 * np.sqrt(length)
  draw_vector(pca.mean_, pca.mean_ + v)
plt.axis('equal')


# %%
# 乳がんのデータ
# 悪性(malignant)，良性(benign)に分けるフィルタ処理
from sklearn.datasets import load_breast_cancer
cancer = load_breast_cancer()
malignant = cancer.data[cancer.target == 0]
benign = cancer.data[cancer.target == 1]


# %%
 # 多くの説明変数において，悪性と良性が重なっていて，境界線を引くのが難しい
# そうであることを確認する
fig, axes = plt.subplots(6,5,figsize=(20,20))
ax = axes.ravel()
for i in range(30):
  _, bins = np.histogram(cancer.data[:,i], bins = 50)
  ax[i].hist(malignant[:,i], bins, alpha = .5)
  ax[i].hist(benign[:,i], bins, alpha = .5)
  ax[i].set_title(cancer.feature_names[i])
  ax[i].set_yticks(())
ax[0].set_ylabel('Count')
ax[0].legend(['malignant','benign'],loc='best')
fig.tight_layout()


# %%
 # そこで，主成分分析して次元を圧縮
# まず標準化
sc = StandardScaler()
X_std = sc.fit_transform(cancer.data)
 # 主成分分析
pca = PCA(n_components = 2)
pca.fit(X_std)
X_pca = pca.transform(X_std)
 # 結果の表示
print('X_pca shape:{}'.format(X_pca.shape))
print('Explained variance ratio:{}'.format(pca.explained_variance_ratio_))


# %%
X_pca = pd.DataFrame(X_pca, columns=['pc1','pc2'])
X_pca = pd.concat([X_pca, pd.DataFrame(cancer.target, columns=['target'])],axis = 1)
pca_malignant = X_pca[X_pca['target'] == 0]
pca_benign = X_pca[X_pca['target'] == 1]
ax = pca_malignant.plot.scatter(x='pc1', y='pc2', color='red', label='malignant')
pca_benign.plot.scatter(x='pc1', y='pc2', color='blue', label='benign', ax=ax)
