# %%
s=3*4
s=str(s)
s=s+'abc'
s=2*s
print(s)


# %%
my_list=[3,4,8,5]
my_list.append(2)
my_list.pop(2)
my_list=2*my_list
my_list.insert(3,6)
print(my_list)


# %%
sum=0
for i in range(10):
 sum=sum+i
print(sum)


# %%
import random
list=[]
sum=0
for i in range(10):
 list.append(random.randint(0,100))
 sum=sum+list[i]
print(sum)


# %%
import random
list=[]
x={'閾値':30}
for i in range(10):
 value=random.randint(0,100)
 if value>x['閾値']:
  list.append(value)
print(list)


# %%
import random
n=60
e_score=[]
m_score=[]
j_score=[]
e_sum=0
m_sum=0
j_sum=0

for i in range(n):
  e_score.append(random.randrange(0,101,5))
  m_score.append(random.randrange(0,101,5))
  j_score.append(random.randrange(0,101,5))


# %%
import random
n=60
e_score=[]
m_score=[]
j_score=[]
e_sum=0
m_sum=0
j_sum=0

for i in range(n):
  e_score.append(random.randrange(0,101,5))
  m_score.append(random.randrange(0,101,5))
  j_score.append(random.randrange(0,101,5))
  e_sum=e_sum+e_score[i]
  m_sum=m_sum+m_score[i]
  j_sum=j_sum+j_score[i]

print('英語の平均点：{:.2f}'.format(e_sum/n))
print('数学の平均点：{:.2f}'.format(m_sum/n))
print('国語の平均点：{:.2f}'.format(j_sum/n))


# %%
import random
n=60
e_score=[]
m_score=[]
j_score=[]
e_sum=0
m_sum=0
j_sum=0

for i in range(n):
  e_score.append(random.randrange(0,101,5))
  m_score.append(random.randrange(0,101,5))
  j_score.append(random.randrange(0,101,5))
  
print('英語の最高得点は:{:d}'.format(max(e_score)))
print('数学の最高得点は:{:d}'.format(max(m_score)))
print('国語の最高得点は:{:d}'.format(max(j_score)))
print('英語の最低得点は:{:d}'.format(min(e_score)))
print('数学の最低得点は:{:d}'.format(min(m_score)))
print('国語の最低得点は:{:d}'.format(min(j_score)))
