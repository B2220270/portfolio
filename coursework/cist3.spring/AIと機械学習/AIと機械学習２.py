# %%
import pandas as pd
import matplotlib.pyplot as plt
#母数
popular_number = 10000
#サンプルサイズ（標本サイズ）
sample_size = 2000
#サンプル数（標本数）
sample_number = 300

sample_list = []
for i in range(popular_number):
  sample_list.append(i)

nlist = pd.Series(sample_list)
avdata = []
for i in range(sample_number):
  h_av = nlist.sample(sample_size).mean()
  avdata.append(h_av)
mlist = pd.Series(avdata)
mlist.hist(bins=50)
plt.show()
