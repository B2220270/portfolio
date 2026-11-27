# %%
import pandas as pd

dic1={'Tom':100,'Ken':80,'Jiro':70}
data1=pd.Series(dic1)
print(data1)


# %%
import pandas as pd

dic1={'Date':['8/1','8/2','8/3','8/4','8/5'],'Temperature':[31.0,32.3,28.1,29.5,35.8]}
data1=pd.DataFrame(dic1)
print(data1)


# %%
df1=data1.query('Temperature>=30')
print(df1)


# %%
import pandas as pd

dic1={'Date':['8/1','8/2','8/3','8/4','8/5'],'Temperature':[31.0,32.3,28.1,29.5,35.8]}
data1=pd.DataFrame(dic1)
dic2={'Rainfall':[0,5.3,1.2,0,0.3],'Windspeed':[1.2,5.6,4.0,3.8,2.2]}
data2=pd.DataFrame(dic2)
data3=pd.concat([data1,data2],axis=1)
print(data3)


# %%
import matplotlib.pyplot as plt

x=data3['Date']
y=data3['Temperature']
plt.plot(x,y)
plt.show()


# %%
import pandas as pd
data=pd.read_csv('chitose.csv')
print(data)


# %%
import pandas as pd
data=pd.read_csv('chitose.csv')
max_data=data['temp_max']
min_data=data['temp_min']
max=max_data.max()
min=min_data.min()
max_mean=max_data.mean()
min_mean=min_data.mean()
print('最高気温:{}\n最低気温:{}\n平均気温（最高）:{}\n平均気温（最低）:{}'.format(max,min,max_mean,min_mean))


# %%
data1=pd.read_csv('chitose-snow.csv')
data2=pd.concat([data,data1],axis=1)
snow=data2['snowfall']
snow_min=snow.min()
snow_max=snow.max()
snow_mean=snow.mean()
print('最小降雪量:{}\n最大降雪量:{}\n平均降雪量:{}'.format(snow_min,snow_max,snow_mean))


# %%
import matplotlib.pyplot as plt

x=data2['date']
y=data2['snowfall']
plt.plot(x,y)
plt.show()


# %%
number=data2.query('snowfall>0').count()
print('雪が降った日数\n{}'.format(number))
