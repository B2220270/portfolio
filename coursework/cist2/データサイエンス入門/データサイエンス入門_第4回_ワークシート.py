# %%
def total():
  t=0
  for i in range(1,10):
    t=t+i
  return t

result=total()
print(result)


# %%
def sum(start,end):
  total=0
  for i in range(start,end+1):
    total=total+i
  return total
result=sum(1,10)
print(result)


# %%
import random

def prepare_card():
  symbol_list=['C','D','S','H']
  number_list=[1,2,3,4,5,6,7,8,9,10,11,12,13]
  card_list=[]
  number_list4=number_list*4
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
  random.shuffle(card_list)
  return card_list,card_dict

card_list,card_dict=prepare_card()
print('card_list:',card_list)
print('card_dict:',card_dict)


# %%
def draw_card(card_list,n):
  return card_list[0:n]


# %%
def check_draw_card(draw_card):
  for i in range(len(card_draw)):
    s=card_draw[i]
    print('Card {} is {} {}'.format(i+1,symbol_dict[s[0]],s[1:]))


# %%
symbol_dict={'C':'Clover','S':'Spade','D':'Diamond','H':'Heart'}
card_list, card_dict = prepare_card()
n = int(input('Input shuffle number '))
card_draw = draw_card(card_list,n)
check_draw_card(card_draw)


# %%
symbol_dict={'C':'Clover','S':'Spade','D':'Diamond','H':'Heart'}
card_list, card_dict = prepare_card()
n = int(input('Input shuffle number '))
card_draw = draw_card(card_list,n)
check_draw_card(card_draw)
n_list=[]
while True:
  m=int(input('What number of the cards do you change?'))
  if m<0 and m>n:
    continue
  elif m==0:
    break
  else:
    n_list.append(m)

for i in range(len(card_draw)):
  if i+1 in n_list:
    change=card_list.pop(n)
    card_draw.pop(i)
    card_draw.insert(i,change)

  t=card_draw[i]
  print('Card {} is {} {}'.format(i+1,symbol_dict[t[0]],t[1:]))
