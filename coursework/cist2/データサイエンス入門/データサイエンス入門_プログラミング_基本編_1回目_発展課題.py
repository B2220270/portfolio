# %%
import random
score={}
for i in range(10):
  score['数学']=random.randint(0,100)
  score['英語']=random.randint(0,100)
  score['国語']=random.randint(0,100)
  for key,value in score.items():
    if(value>=50):
      print(i,'番目の人は',key,value,'合格')
    else:
      print(i,'番目の人は',key,value)
