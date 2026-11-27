# %%
import numpy as np
import scipy as sp
import pandas as pd
from pandas import Series, DataFrame
import matplotlib.pyplot as plt
import matplotlib as mpl
import seaborn as sns
sns.set()
# %matplotlib inline
# %precision 3


# %%
pwd


# %%
mkdir dm6


# %%
cd ./dm6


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
sdata_m = pd.read_csv('student-mat.csv')


# %%
sdata_m.head()


# %%
sdata_m = pd.read_csv('student-mat.csv',sep=';')
sdata_m.head()


# %%
sdata_m.info()


# %%
sdata_m['sex'].head(8)


# %%
sdata_m['absences'].head(8)


# %%
sdata_m.groupby('sex')['absences'].mean()


# %%
plt.hist(sdata_m['absences'])
plt.xlabel('absences')
plt.ylabel('count')
plt.grid(True)


# %%
print('平均値：',sdata_m['absences'].mean())
print('中央値：',sdata_m['absences'].median())
print('最頻値：',sdata_m['absences'].mode())


# %%
print('分散：',sdata_m['absences'].var())
print('標準偏差：',sdata_m['absences'].std())


# %%
sdata_m['absences'].describe()


# %%
sdata_m.describe()


# %%
plt.boxplot(sdata_m['absences'])
plt.grid(True)


# %%
plt.boxplot([sdata_m['G1'],sdata_m['G2'],sdata_m['G3']])
plt.grid(True)


# %%
plt.plot(sdata_m['G1'], sdata_m['G3'], 'o')
plt.ylabel('G3 grade')
plt.xlabel('G1 grade')
plt.grid(True)


# %%
print('共分散行列',np.cov(sdata_m['G1'],sdata_m['G3']))
print('G1の分散',sdata_m['G1'].var())
print('G3の分散',sdata_m['G3'].var())


# %%
sp.stats.pearsonr(sdata_m['G1'],sdata_m['G3'])


# %%
np.corrcoef([sdata_m['G1'],sdata_m['G3']])


# %%
sns.pairplot(sdata_m[['Dalc','Walc','G1','G3']])
plt.grid(True)


# %%
plt.plot(sdata_m['G1'], sdata_m['G3'], 'o')
plt.ylabel('G3 grade')
plt.xlabel('G1 grade')
plt.grid(True)


# %%
from sklearn import linear_model
reg = linear_model.LinearRegression()


# %%
X = sdata_m.loc[:, ['G1']].values
Y = sdata_m['G3'].values
reg.fit(X, Y)
print('回帰係数：', reg.coef_)
print('切片：', reg.intercept_)


# %%
plt.scatter(X,Y)
plt.ylabel('G3 grade')
plt.xlabel('G1 grade')
plt.plot(X,reg.predict(X))
plt.grid(True)


# %%
print('決定係数：', reg.score(X,Y))


# %%
import numpy as np
import scipy as sp
import pandas as pd
from pandas import Series, DataFrame
import matplotlib.pyplot as plt
import matplotlib as mpl
import seaborn as sns
sns.set()
# %matplotlib inline
# %precision 3


# %%
pwd


# %%
mkdir dm6


# %%
cd ./dm6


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
sdata_p = pd.read_csv('student-por.csv')


# %%
sdata_p.head()


# %%
sdata_p = pd.read_csv('student-por.csv',sep=';')
sdata_p.head()


# %%
sdata_p.info()


# %%
sdata_p['sex'].head(8)


# %%
sdata_p['absences'].head(8)


# %%
sdata_p.groupby('sex')['absences'].mean()


# %%
plt.hist(sdata_p['absences'])
plt.xlabel('absences')
plt.ylabel('count')
plt.grid(True)


# %%
print('平均値：',sdata_p['absences'].mean())
print('中央値：',sdata_p['absences'].median())
print('最頻値：',sdata_p['absences'].mode())


# %%
print('分散：',sdata_p['absences'].var())
print('標準偏差：',sdata_p['absences'].std())


# %%
sdata_p['absences'].describe()


# %%
sdata_p.describe()


# %%
plt.boxplot(sdata_p['absences'])
plt.grid(True)


# %%
plt.boxplot([sdata_p['G1'],sdata_p['G2'],sdata_p['G3']])
plt.grid(True)


# %%
plt.plot(sdata_p['G1'], sdata_p['G3'], 'o')
plt.ylabel('G3 grade')
plt.xlabel('G1 grade')
plt.grid(True)


# %%
print('共分散行列',np.cov(sdata_p['G1'],sdata_p['G3']))
print('G1の分散',sdata_p['G1'].var())
print('G3の分散',sdata_p['G3'].var())


# %%
sp.stats.pearsonr(sdata_p['G1'],sdata_p['G3'])


# %%
np.corrcoef([sdata_p['G1'],sdata_p['G3']])


# %%
sns.pairplot(sdata_p[['Dalc','Walc','G1','G3']])
plt.grid(True)


# %%
plt.plot(sdata_p['G1'], sdata_p['G3'], 'o')
plt.ylabel('G3 grade')
plt.xlabel('G1 grade')
plt.grid(True)


# %%
from sklearn import linear_model
reg = linear_model.LinearRegression()


# %%
X = sdata_p.loc[:, ['G1']].values
Y = sdata_p['G3'].values
reg.fit(X, Y)
print('回帰係数：', reg.coef_)
print('切片：', reg.intercept_)


# %%
plt.scatter(X,Y)
plt.ylabel('G3 grade')
plt.xlabel('G1 grade')
plt.plot(X,reg.predict(X))
plt.grid(True)


# %%
print('決定係数：', reg.score(X,Y))
