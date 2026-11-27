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
pwd


# %%
mkdir dm6


# %%
cd dm6


# %%
import requests, zipfile
from io import StringIO
import io


# %%
url = 'http://archive.ics.uci.edu/ml/machine-learning-databases/00356/student.zip'
r = requests.get(url, stream=True)
z = zipfile.ZipFile(io.BytesIO(r.content))
z.extractall()


# %%
ls


# %%
sdata_m = pd.read_csv('student-mat.csv', sep=';')


# %%
sdata_m.head()


# %%
plt.plot(sdata_m['G1'], sdata_m['G3'], 'o')
plt.ylabel('G3 grade')
plt.xlabel('G1 grade')
plt.grid(True)


# %%
from sklearn import linear_model
reg = linear_model.LinearRegression()
X = sdata_m.loc[:,['G1']].values
Y = sdata_m['G3'].values
reg.fit(X, Y)
print('回帰係数 a= ',reg.coef_)
print('切片 b= ',reg.intercept_)


# %%
plt.plot(sdata_m['G1'], sdata_m['G3'], 'o')
plt.ylabel('G3 grade')
plt.xlabel('G1 grade')
plt.plot(X, reg.predict(X))
plt.grid(True)


# %%
print('決定係数：',reg.score(X, Y))


# %%
# データ取得
url = 'http://archive.ics.uci.edu/ml/machine-learning-databases/autos/\
imports-85.data'
res = requests.get(url).content
# 取得データをPandasのDataFrameオブジェクトとして読み込む
auto = pd.read_csv(io.StringIO(res.decode('utf-8')), header=None)
# データの列にラベルを設定
auto.columns = ['symboling','normalized-losses','make','fuel-type',\
'aspiration','num-of-doors','body-style','drive-wheels',\
'engine-location','wheel-base','length','width','height',\
'curb-weight', 'engine-type','num-of-cylinders',\
'engine-size','fuel-system','bore','stroke',\
'compression-ratio','horsepower', 'peak-rpm','city-mpg',\
'highway-mpg','price']


# %%
print('自動車データの形式:{}'.format(auto.shape))


# %%
auto.head()


# %%
auto = auto[['price','length','engine-size']]
auto.isin(['?']).sum()


# %%
auto = auto.replace('?', np.nan).dropna()
print('自動車データの形式:{}'.format(auto.shape))


# %%
print('データ型の確認(変換前)\n{}'.format(auto.dtypes))


# %%
auto = auto.assign(price=pd.to_numeric(auto.price))
print('データ型の確認(変換後)\n{}'.format(auto.dtypes))


# %%
auto.corr()


# %%
X = auto.drop('price', axis=1)
y = auto['price']
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.5,random_state=0)

from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(X_train,y_train)
print('決定係数(train):{:.3f}'.format(model.score(X_train,y_train)))
print('決定係数(test):{:.3f}'.format(model.score(X_test,y_test)))
print('\n回帰係数\n{}'.format(pd.Series(model.coef_, index=X.columns)))
print('切片:{:.3f}'.format(model.intercept_))


# %%
url = 'http://archive.ics.uci.edu/ml/machine-learning-databases/adult/\
adult.data'
res = requests.get(url).content
adult = pd.read_csv(io.StringIO(res.decode('utf-8')), header=None)
adult.columns = ['age','workclass','fnlwgt','education','education-num',\
 'marital-status','occupation','relationship','race','sex',\
 'capital-gain','capital-loss','hours-per-week',\
 'native-country','flg-50K']
print('データの形式:{}'.format(adult.shape))
print('欠損数:{}'.format(adult.isnull().sum().sum()))
adult.head()


# %%
adult.groupby('flg-50K').size()


# %%
adult['fin_flg'] = adult['flg-50K'].map(lambda x: 1 if x== ' >50K' else 0)
adult.groupby('fin_flg').size()


# %%
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
X = adult[['age','fnlwgt','education-num','capital-gain','capital-loss','hours-per-week']]
y = adult['fin_flg']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.5, random_state=0)
model = LogisticRegression()
model.fit(X_train,y_train)
print('正解率(train):{:,.3f}'.format(model.score(X_train,y_train)))
print('正解率(test):{:,.3f}'.format(model.score(X_test,y_test)))


# %%
from sklearn.preprocessing import StandardScaler
sc = StandardScaler()
sc.fit(X_train)
X_train_std = sc.transform(X_train)
X_test_std = sc.transform(X_test)
model = LogisticRegression()
model.fit(X_train_std,y_train)
print('正解率(train):{:,.3f}'.format(model.score(X_train_std,y_train)))
print('正解率(test):{:,.3f}'.format(model.score(X_test_std,y_test)))


# %%
model.coef_
