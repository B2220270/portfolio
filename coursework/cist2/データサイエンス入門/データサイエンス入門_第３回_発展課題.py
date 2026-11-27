# %%
import random
symbol_list=['C','S','D','H']
number_list=[1,2,3,4,5,6,7,8,9,10,11,12,13]
card_list=[]
number_list4=number_list*4
sum=0

for symbol in symbol_list:
  for number in range(1,14):
   if number==1:
     card=symbol+'A' 
   elif number==11:
     card=symbol+'J'
   elif number==12:
     card=symbol+'Q'
   elif number==13:
     card=symbol+'K'
   else:
     card=symbol+str(number)
   card_list.append(card)

card_dict=dict(zip(card_list,number_list4))
print(card_dict)
random.shuffle(card_list)
for i in range(5):
  j=card_dict[card_list[i]]
  print(j)
  sum=sum+j
print('総和は',sum)
