# %%
import numpy as np

score=np.array([[65,92,18,68,11,69,88,59,29,60],[60,48,54,34,56,59,73,84,36,70]])
min=score.min(axis=1)
max=score.max(axis=1)
mean=score.mean(axis=1)

A=score.argmax(axis=1)
B=score.argmin(axis=1)

print('科目A 最大値：{} {}番目 最小値：{} {}番目 平均値：{}'.format(max[0],A[0]+1,min[0],B[0]+1,mean[0]))
print('科目B 最大値：{} {}番目 最小値：{} {}番目 平均値：{}'.format(max[1],A[1]+1,min[1],B[1]+1,mean[1]))
