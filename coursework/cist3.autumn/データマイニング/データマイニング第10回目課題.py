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
import requests, zipfile
import io
url = 'http://archive.ics.uci.edu/ml/machine-learning-databases/mushroom/\
agaricus-lepiota.data'
res = requests.get(url).content
mushroom = pd.read_csv(io.StringIO(res.decode('utf-8')), header=None)
mushroom.columns = ['classes','cap_shape','cap_surface','cap_color','odor',\
                    'bruises', 'gill_attachment','gill_spacing','gill_size',\
                    'gill_color','stalk_shape','stalk_root',\
                    'stalk_surface_above_ring','stalk_surface_below_ring',\
                    'stalk_color_above_ring','stalk_color_below_ring',\
                    'veil_type','veil_color','ring_number','ring_type',\
                    'spore_print_color','population','habitat']
mushroom.head()


# %%
print('データの形式:{}'.format(mushroom.shape))
print('データの欠損数:{}'.format(mushroom.isnull().sum().sum()))


# %%
mushroom_dummy = pd.get_dummies(mushroom[['gill_color','gill_attachment',\
                                          'odor','cap_color']], dtype=int)
mushroom_dummy


# %%
mushroom_dummy['flg'] = mushroom['classes'].map(lambda x: 1 if x == 'p' else 0)
mushroom_dummy


# %%
mushroom_dummy.groupby(['cap_color_c','flg'])['flg'].count().unstack()


# %%
mushroom_dummy.groupby(['gill_color_b','flg'])['flg'].count().unstack()


# %%
-0.5*np.log2(0.5) -0.5*np.log2(0.5)


# %%
-0.001*np.log2(0.001)-0.999*np.log2(0.999)


# %%
def calc_entropy(p):
 return ( -p * np.log2(p) - (1-p) * np.log2(1-p) )


# %%
p = np.arange(0.001,0.999,0.01)
plt.plot(p, calc_entropy(p))
plt.xlabel('probability')
plt.ylabel('entropy')
plt.grid(True)


# %%
mushroom_dummy.groupby('flg')['flg'].count()


# %%
p_init = 4208 / (4208 + 3916)
p_init


# %%
entropy_init = -p_init*np.log2(p_init) - (1 - p_init)*np.log2(1 - p_init)
print('初期値:{:.3f}'.format(entropy_init))


# %%
mushroom_dummy.groupby(['cap_color_c','flg'])['flg'].count().unstack()


# %%
p_ccc0 = 4176 / (4176 + 3914)
entropy_ccc0 = - p_ccc0*np.log2(p_ccc0) - (1 - p_ccc0)*np.log2(1 - p_ccc0)
print('cap_color_c=0:{:.3f}'.format(entropy_ccc0))


# %%
p_ccc1 = 32 / (32 + 12)
entropy_ccc1 = - p_ccc1*np.log2(p_ccc1) - (1 - p_ccc1)*np.log2(1 - p_ccc1)
print('cap_color_c=1:{:.3f}'.format(entropy_ccc1))


# %%
entropy_ccc_after = (4176+3904)/(4208+3916)*entropy_ccc0 + (32+12)/(4208+3916)*entropy_ccc1
print('cap_color_cを選択後のエントロピー:{:.3f}'.format(entropy_ccc_after))


# %%
print('説明変数cap_color_cを選択した情報利得：{:.3f}'.format(entropy_init - entropy_ccc_after))


# %%
mushroom_dummy.groupby(['gill_color_b','flg'])['flg'].count().unstack()


# %%
p_gcb0 = 4208 / (4208 + 2188)
entropy_gcb0 = - p_gcb0*np.log2(p_gcb0) - (1 - p_gcb0)*np.log2(1 - p_gcb0)
print('gill_color_b=0:{:.3f}'.format(entropy_gcb0))


# %%
p_gcb1 = 0 / (0 + 1728)
entropy_gcb1 = - (1 - p_gcb1)*np.log2(1 - p_gcb1)
print('gill_color_b=1:{:.3f}'.format(entropy_gcb1))


# %%
entropy_gcb_after = (4208+2188)/(4208+3916)*entropy_gcb0 + \
 (0+1728)/(4208+3916)*entropy_gcb1
print('gill_color_bを選択後のエントロピー:{:.3f}'.format(entropy_gcb_after))


# %%
print('説明変数gill_color_bを選択した情報利得：{:.3f}'.format(entropy_init - entropy_gcb_after))


# %%
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
X = mushroom_dummy.drop('flg', axis=1)
y = mushroom_dummy['flg']
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0)
model = DecisionTreeClassifier(criterion='entropy', max_depth=5, random_state=0)
model.fit(X_train, y_train)
print('正解率(train):{:.3f}'.format(model.score(X_train,y_train)))
print('正解率(test):{:.3f}'.format(model.score(X_test,y_test)))


# %%
from sklearn import tree
feature_names = list(X.columns)
print(tree.export_text(model,feature_names=feature_names))


# %%
fig = plt.figure(figsize=(22,15))
_ = tree.plot_tree(model,feature_names=feature_names, fontsize=12,filled=True)
