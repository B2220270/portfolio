# %%
import numpy as np
# %precision 3


# %%
data = np.array([3,5,7,2,1])
data


# %%
print('次元数：',data.ndim)
print('要素数：',data.size)


# %%
k = 0
data2 = data
for i in data:
  i = i*2
  data2[k] = i
  k = k+1
print('2倍',data2)


# %%
data*2
data


# %%
print('積：',np.array([2,4,6])*np.array([1,2,3]))
print('商：',np.array([2,4,6])/np.array([1,2,3]))
print('べき乗：',np.array([2,4,6])**3)


# %%
print(data)
data.sort()
print(data)


# %%
print(data)
print('Max=',data.max())
print('Min=',data.min())
print('Sum=',data.sum())
print('積み上げ和=',data.cumsum())
print('比率=',data.cumsum()/data.sum())


# %%
import numpy.random as random
random.seed(0)


# %%
rnd_data = random.randn(20)
print(rnd_data)


# %%
import matplotlib as mpl
import matplotlib.pyplot as plt


# %%
# %matplotlib inline


# %%
x = np.random.randn(20)
y = np.sin(x)
plt.figure(figsize=(20,6))
plt.plot(x,y,'o')
plt.grid(True)


# %%
data = np.array([4,5,7,1,3,2,6,8,9,0])
print(random.choice(data,10))
print(random.choice(data,10,replace=False))


# %%
import scipy.linalg as linalg
matrix = np.array([[1,-1,-1],[-1,1,-1],[-1,-1,1]])
print('行列 A=')
print(matrix)
print('行列式 detA=',linalg.det(matrix))
print('逆行列 A^{-1}=')
print(linalg.inv(matrix))


# %%
eig_value, eig_vector = linalg.eig(matrix)
print('固有値=',eig_value)
print('固有ベクトル=')
print(eig_vector)


# %%
def func(x):
  return(x**2 + 2*x +1)

x = np.arange(-10,10)
plt.figure(figsize = (20,6))
plt.plot(x,func(x))
plt.grid(True)


# %%
from scipy.optimize import newton
print('解の近似値=',newton(func,0))


# %%
np.random.seed(1)
data_x = np.arange(1000)
data_y = np.random.randn(1000).cumsum()
plt.figure(figsize=(20,6))
plt.plot(data_x,data_y,label='LABEL')
plt.legend()
plt.grid(True)


# %%
plt.figure(figsize=(20,6))
plt.subplot(2,2,1)
x = np.linspace(-10,10,100)
plt.plot(x,np.sin(x))
plt.subplot(2,2,2)
x = np.linspace(-10,10,100)
plt.plot(x,np.sin(2*x))
plt.subplot(2,2,3)
x = np.linspace(-10,10,100)
plt.plot(x,np.sin(3*x))
plt.subplot(2,2,4)
x = np.linspace(-10,10,100)
plt.plot(x,np.sin(4*x))


# %%
random.seed(2)
plt.figure(figsize = (20,6))
plt.hist(np.random.randn(10**5)*10+50,bins=60,range=(20,80))
plt.grid(True)
