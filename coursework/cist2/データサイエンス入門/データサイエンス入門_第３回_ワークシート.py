# %%
symbol_list=['C','S','D','H']
card_list=[]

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

print(card_list)


# %%
import random
symbol_list=['C','S','D','H']
card_list=[]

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
   random.shuffle(card_list)
print(card_list)


# %%
import random
symbol_list=['C','S','D','H']
card_list=[]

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
   random.shuffle(card_list)

drawn=card_list.pop(0)
print(drawn)


# %%
import random
symbol_list=['C','S','D','H']
card_list=[]
card_draw=[]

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
   random.shuffle(card_list)
   
for i in range(5):
  drawn=card_list.pop(0)
  card_draw.append(drawn)
print(card_draw)


# %%
import random
symbol_list=['C','S','D','H']
card_list=[]
card_draw=[]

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

random.shuffle(card_list)   
card_draw=[card_list.pop(0) for i in range(5)]
print(card_draw)


# %%
import random
symbol_list=['C','S','D','H']
card_list=[]
card_draw=[]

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

random.shuffle(card_list)   
card_draw=card_list[0:5]
print(card_draw)


# %%
import random
symbol_list=['C','S','D','H']
card_list=[]
card_draw=[]
s=[]
symbol_dict={'C':'Clover','S':'Spade','D':'Diamond','H':'Heart'}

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

random.shuffle(card_list)
card_draw=card_list[0:5]
for i in range(5):
  s=card_draw[i]
  print('Card {} is {} {}'.format(i+1,symbol_dict[s[0]],s[1:]))
