# %%
import pandas as pd


# %%
from pandas import Series


# %%
s_data = pd.Series([0,10,20,30,40])
print(s_data)


# %%
s_data2 = pd.Series(
 [0,10,20,30,40],
 index=['a','b','c','d','e'])
print(s_data2)


# %%
print('s_data')
print('data:',s_data.values)
print('index:',s_data.index)


# %%
print('s_data2')
print('data:',s_data2.values)
print('index:',s_data2.index)


# %%
from pandas import DataFrame


# %%
t_data1 = {'ID':['100','200','300','400'],
          'Name':['John','Richard','Steve','Ellen'],
          'City':['New York','New York','Seattle','Washington'],
          'Age':[30,46,21,18]}
f_data1 = DataFrame(t_data1)
print(f_data1)


# %%
f_data2 = DataFrame(t_data1,index=['a','b','c','d'])
print(f_data2)


# %%
f_data2


# %%
f_data1.T


# %%
f_data1.Age


# %%
f_data1.Name


# %%
f_data1[['Name','City']]


# %%
f_data1[f_data1['City'] == 'New York']


# %%
f_data1[f_data1['City'].isin(['New York','Washington'])]


# %%
f_data1.drop({'Age'}, axis = 1)


# %%
f_data2


# %%
f_data1 = f_data1.drop(['Age'], axis = 1)
f_data1


# %%
f_data1.drop([1,3], axis =0)


# %%
f_data1


# %%
t_data3 = {'ID':['100','200','300','400'],
          'Class':['A','B','B','A'],
          'Math':[100,49,78,87],
          'Eng':[43,80,83,90]}
f_data3 = DataFrame(t_data3)
f_data3


# %%
pd.merge(f_data1,f_data3)


# %%
print(f_data3.groupby('Class')['Math'].mean())
print(f_data3.groupby('Class')['Math'].max())


# %%
f_data3.Math.sort_values()


# %%
f_data3.sort_values('Math')


# %%
f_data3.sort_values('Math',ascending = False)


# %%
import numpy as np
f_data3 = f_data3.replace('B',np.nan)
f_data3


# %%
f_data3.isnull()


# %%
f_data3.isnull().sum()


# %%
f_data3 = f_data3.replace(np.nan,'X')
f_data3
