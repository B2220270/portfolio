# %%
import numpy as np

data=np.array([1,2,3,4,5])
print(data)


# %%
import numpy as np

x=np.array([[1,2],[4,5]])
print(x)


# %%
import numpy as np

data1=np.array([[1,2],[4,5]])
data2=np.array([[0,1],[-2,3]])
data3=data1+data2
print(data3)


# %%
import numpy as np

data1=np.array([[1,2,3],[4,5,6]])
data2=np.array([[3,4],[6,8],[10,11]])
data3=np.dot(data1,data2)
print(data3)


# %%
import numpy as np

score=np.array([65,92,18,68,11,69,88,59,29,60])
score_min=score.min()
score_max=score.max()
score_mean=score.mean()
print('最大値：{} 最小値：{} 平均値：{}'.format(score_max,score_min,score_mean))


# %%
import numpy as np

score=np.array([[65,92,18,68,11,69,88,59,29,60],[60,48,54,34,56,59,73,84,36,70]])
min=score.min(axis=1)
max=score.max(axis=1)
mean=score.mean(axis=1)
print('科目A 最大値：{} 最小値：{} 平均値：{}'.format(max[0],min[0],mean[0]))
print('科目B 最大値：{} 最小値：{} 平均値：{}'.format(max[1],min[1],mean[1]))
