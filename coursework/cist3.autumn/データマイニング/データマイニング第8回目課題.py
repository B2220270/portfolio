# %%
import numpy as np
import numpy.random as random
import scipy as sp
import pandas as pd
from pandas import Series,DataFrame


# %%
import matplotlib.pyplot as plt
import matplotlib as mpl
import seaborn as sns
sns.set()
# %matplotlib inline
# %precision 3


# %%
hier_df = DataFrame(np.arange(9).reshape((3,3)),index = [['a','b','c'],[2,4,6]],columns = [['Hokkaido','Okinawa','Tokyo'],['Green','Purple','Red']])
hier_df


# %%
hier_df.index.names = ['key1','key2']
hier_df.columns.names = ['city','color']
hier_df


# %%
hier_df['Hokkaido']


# %%
hier_df.groupby(axis=0,level = 'key2').sum()


# %%
hier_df.groupby(axis=1,level = 'color').sum()


# %%
hier_df.drop(['b'])


# %%
hier_df


# %%
hier_df = hier_df.drop(['b'])
hier_df


# %%
data1 = {'id':['324','423','722'],'name':['Hiroki','Kurumu','Akira'],'city':['Mie','Nagano','Fukuoka'],'birth_year':[1999,1998,1997]}
df1 = DataFrame(data1)
df1


# %%
data2 = {'id':['324','400','722'],'math':[90,100,60],'english':[100,80,70]}
df2 = DataFrame(data2)
df2


# %%
print('(内部)結合')
pd.merge(df1,df2,on = 'id')


# %%
print('左外部結合')
pd.merge(df1,df2,how = 'left')


# %%
print('右外部結合')
pd.merge(df1,df2,how = 'right')


# %%
print('全結合')
pd.merge(df1,df2,how = 'outer')


# %%
data3 = {'id':['324','423','722','928','112','915','042','324'],'name':['Hiroki','Kurumu','Akira','Syotaro','Kenta','Rui','Syogo','Hiroki'],'city':['Mie','Nagano','Fukuoka','Hyogo','Tokyo','Tokyo','Osaka','Mie'],'birth_year':[1999,1998,1997,1995,1995,1998,1992,1999]}
df3 = DataFrame(data3)
df3


# %%
df13 = pd.concat([df1,df3])
df13


# %%
df13.duplicated()


# %%
df13.drop_duplicates()


# %%
df13


# %%
df13 = df13.drop_duplicates()
df13


# %%
city_map = {'Fukuoka':'Kyusyu','Hyogo':'Kinki','Tokyo':'Kanto','Nagano':'Chubu','Osaka':'Kinki','Mie':'Kinki'}
city_map


# %%
df13['region'] = df13['city'].map(city_map)
df13


# %%
df13['decades'] = df13['birth_year'].map(lambda x:str(x)[0:3])
df13


# %%
birth_year_bins = [1990,1995,2000,2005]
birth_year_cut_data = pd.cut(df13.birth_year,birth_year_bins)
birth_year_cut_data


# %%
birth_year_cut_data = pd.cut(df13.birth_year,birth_year_bins,right=False)
birth_year_cut_data


# %%
pd.value_counts(birth_year_cut_data)


# %%
group_names = ['early1990s','late1990s','early2000s']
birth_year_cut_data = pd.cut(df13.birth_year,birth_year_bins,labels=group_names)
pd.value_counts(birth_year_cut_data)


# %%
df13.groupby('city').size()


# %%
df13.groupby('city')['birth_year'].mean()


# %%
df13.groupby(['region','city'])['birth_year'].mean()


# %%
for group,subdf in df13.groupby('region'):
  print('=================================================================================')
  print('Region Name:{0}'.format(group))
  print(subdf)


# %%
import numpy as np
from numpy import nan as NA
import pandas as pd
df = pd.DataFrame(np.random.rand(10,6))
df


# %%
df.iloc[2,4] = NA
df.iloc[4:6,4] = NA
df.iloc[6:,1] = NA
df


# %%
df.dropna()


# %%
df[[0,1,2]].dropna()


# %%
df.fillna(method = 'ffill')


# %%
df.fillna(df.mean())


# %%
df.mean()


# %%
x = [1,2,3]
y = [16,4,98]
plt.figure(figsize=(10,6))
plt.bar(x,y,align='center',width=0.5)
plt.xticks(x,['S','A','B'])
plt.xlabel('Level')
plt.ylabel('Score')
plt.grid(True)


# %%
x = [1,2,3]
y = [16,4,98]
plt.figure(figsize=(10,6))
plt.barh(x,y,align='center')
plt.yticks(x,['S','A','B'])
plt.ylabel('Level')
plt.xlabel('Score')
plt.grid(True)


# %%
y1 = np.array([16,89,22])
y2 = np.array([24,58,72])
x = np.arange(len(y1))
w = 0.4
plt.figure(figsize=(10,6))
plt.bar(x,y1,color='black',width=w,label='1-1',align='center')
plt.bar(x+w,y2,color='green',width=w,label='2-1',align='center')
plt.legend(loc='best')
plt.xticks(x+w/2,['S','A','B'])
plt.grid(True)


# %%
height1 = np.array([200,400,600,400,500])
height2 = np.array([800,700,400,600,500])
x=np.array([1,2,3,4,5])
plt.figure(figsize=(10,6))
p1=plt.bar(x,height1,color='green')
p2=plt.bar(x,height2,bottom=height1,color='lightgreen')
plt.legend((p1[0],p2[0]),('S','A'))


# %%
labels = ['Baseball','Soccer','Basketball','Tennis']
sizes = [16,32,64,59]
colors = ['yellowgreen','gold','lightskyblue','lightcoral']
explode = (0,0,0.1,0)
plt.figure(figsize=(15,6))
plt.pie(sizes,explode=explode,labels=labels,colors=colors,autopct='%1.1f%%',shadow=True,startangle=90)
plt.axis('equal')


# %%
N=16
x=np.random.rand(N)
y=np.random.rand(N)
colors=np.random.rand(N)
area=6*np.pi*(14*np.random.rand(N))**4
plt.figure(figsize=(15,6))
plt.scatter(x,y,s=area,c=colors,alpha=0.5)
plt.grid(True)
