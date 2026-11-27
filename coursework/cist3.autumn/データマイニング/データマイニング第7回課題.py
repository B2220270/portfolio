# %%
import numpy as np
import numpy.random as random
import scipy as sp


# %%
import matplotlib.pyplot as plt
import matplotlib as mpl
import seaborn as sns
sns.set()
# %matplotlib inline
# %precision 3


# %%
sample_array = np.arange(12)
print('sample_array: ',sample_array)


# %%
print(sample_array)
sample_array_slice = sample_array[2:7]
print(sample_array_slice)


# %%
sample_array_slice[0:3] = 100
print(sample_array_slice)
print(sample_array)


# %%
sample_array_copy = np.copy(sample_array)
print(sample_array_copy)
sample_array_copy[4:7] = 500
print(sample_array_copy)
print(sample_array)


# %%
 sample_names = np.array(['b','c','a','c','d'])
 random.seed(0)
 data = random.randn(5,5)
 print(sample_names)
 print(data)


# %%
sample_names == 'a'


# %%
data[sample_names == 'a']


# %%
sample_names == 'c'


# %%
data[sample_names == 'c']


# %%
cond_data = np.array([True,False,True])
x_array = np.array([3,4,6])
y_array = np.array(['b','c','a'])
print(np.where(cond_data,x_array,y_array))


# %%
cond_data2 = np.array([False,False,True])
print(np.where(cond_data2,x_array,y_array))


# %%
 print(cond_data)
 print(np.unique(cond_data))


# %%
print(cond_data)


# %%
sample_u = np.array([4,6,3,7,1,4,8,5,13])
print(sample_u)
print(np.unique(sample_u))
print(sample_u)


# %%
sample_data = np.arange(12)
print('元データ：',sample_data)
print('平方根：',np.sqrt(sample_data))
print('ネイピア指数関数',np.exp(sample_data))


# %%
sample_multi1 = np.arange(9).reshape(3,3)
print(sample_multi1)
print('最小値：', sample_multi1.min())
print('最大値：', sample_multi1.max())
print('平均値：', sample_multi1.mean())
print('合計：', sample_multi1.sum())
print('行の合計：', sample_multi1.sum(axis=1))
print('列の合計：', sample_multi1.sum(axis=0))


# %%
cond_data = np.array([True, False, True])
print('True -> Any ? ',cond_data.any())
print('Trie -> All ? ',cond_data.all())


# %%
cond_data = np.array([True, True, True])
print('True -> Any ? ',cond_data.any())
print('Trie -> All ? ',cond_data.all())


# %%
cond_data = np.array([False, False, False])
print('True -> Any ? ',cond_data.any())
print('Trie -> All ? ',cond_data.all())


# %%
sample_multi2 = np.array([[1,2,3,4],[2,3,4,5],[3,4,5,6],[4,5,6,7]])
print(sample_multi2)
print('７以上の数はいくつ？ ->',(sample_multi2 >= 7).sum(), '個')
print('５未満の数はいくつ？ ->',(sample_multi2 < 5).sum(), '個')


# %%
print(sample_multi2)
print('対角成分：',np.diag(sample_multi2))
print('対角成分の和：',np.trace(sample_multi2))


# %%
sample_array = np.arange(14)
print(sample_array)
print(sample_array.reshape(2,7))
print(sample_array.reshape(7,2))


# %%
sample_array2 = np.array([[2,4,6],[8,5,9]])
sample_array3 = np.array([[1,8,7],[7,5,1]])
print(sample_array2)
print(sample_array3)
sample_array23 = np.concatenate([sample_array2,sample_array3],axis=0)
print('縦につないだ：')
print(sample_array23)
sample_array32 = np.concatenate([sample_array2,sample_array3],axis=1)
print('横につないだ：')
print(sample_array32)


# %%
first, second, third = np.split(sample_array23,[1,3])
print('first=',first)
print('second=')
print(second)
print('third=',third)


# %%
print('first[0]=',first[0])
print('second[0]=',second[0])
print('second[1]=',second[1])
print('third[0]=',third[0])


# %%
first3 = first.repeat(4)
print(first3)
second2 = second.repeat(6)
print(second2)


# %%
sample_array = np.arange(4,10)
print(sample_array)
sample_array2 = sample_array + 4
print(sample_array2)


# %%
x = np.linspace(0, 10, num=11, endpoint=True)
y = np.sin(-x**2/5.0)
plt.plot(x,y,'o')
plt.grid(True)


# %%
from scipy import interpolate
f = interpolate.interp1d(x, y, 'linear')
plt.plot(x,f(x),'-')
plt.grid(True)


# %%
f2 = interpolate.interp1d(x, y, 'cubic')
xnew = np.linspace(0, 10, num=30, endpoint=True)
plt.plot(xnew, f2(xnew), '--')
plt.grid(True)


# %%
plt.plot(x, y ,'o', xnew, f(xnew), '-', xnew, f2(xnew), '--')
plt.legend(['data', 'linear', 'cubic'], loc='best')
plt.grid(True)


# %%
from scipy import integrate
import math


# %%
def calcPi(x):
  return 4/(1+x**2)
integrate.quad(calcPi, 0, 1)


# %%
import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D


# %%
def lorenz_func(v, t, p, r, b):
  return [-p*v[0]+p*v[1], -v[0]*v[2]+r*v[0]-v[1], v[0]*v[1]-b*v[2]]


# %%
p = 10
r =28
b = 8/3
v0 = [0.1, 0.1, 0.1]
t = np.arange(0, 100, 0.02)
v = odeint(lorenz_func, v0, t, args=(p, r ,b))
fig = plt.figure()
ax = fig.add_subplot(projection='3d')
ax.plot(v[:,0], v[:, 1], v[:,2])
plt.title('Lorenz')
plt.grid(True)
