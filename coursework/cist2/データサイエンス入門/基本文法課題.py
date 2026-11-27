# %%
import random

def prepare_card():
  symbol_list=['C','S','D','H']
  card_list=[]
  player1=[]
  player2=[]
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

  for i in range(5):
    random.shuffle(card_list)
    drawn=card_list.pop(0)
    player1.append(drawn)
  for i in range(5):
    random.shuffle(card_list)
    drawn=card_list.pop(0)
    player2.append(drawn)

  return card_list,player1,player2

s=prepare_card()
card_list=s[0]
a=s[1]
b=s[2]
print("プレイヤー1の手札は\n",a)
print("プレイヤー2の手札は\n",b)

def total(player):
  sum=0

  for i in range(len(player)):
    s=list(player[i])
    if s[1]=='J' or s[1]=='Q' or s[1]=='K':
      sum+=500
    elif s[1]=='A':
      sum+=1000
    else:
      sum+=100

  return sum

sum1=total(a)
print("プレイヤー１の持ち金は{}円です。".format(sum1))
sum2=total(b)
print("プレイヤー２の持ち金は{}円です。".format(sum2))

def card_draw(card_list):
  card_draw=[]
  random.shuffle(card_list)
  drawn=card_list.pop(0)
  card_draw.append(drawn)
  s=card_draw[0]
  if s[1]=='J' or s[1]=='Q' or s[1]=='K':
    money=500
  elif s[1]=='A':
    money=1000
  else:
    money=100

  return card_list,card_draw,money

def player(sum,money):
  sum=sum+2*money

  return sum

def another_player(sum,money):
  sum-=money

  return sum

for i in card_list:
  t=card_draw(card_list)
  card_list=t[0]
  card_draw1=t[1]
  money1=t[2]
  sum2=another_player(sum2,money1)
  print("プレイヤー1が{}のカードを引きました".format(card_draw1[0]))
  print("プレイヤー2はプレイヤー1に{}円渡します".format(money1))
  if sum2<0:
    minus_sum1=money1+sum2
    print("プレイヤー2はプレイヤー1に{}円借金です".format((-1)*sum2))
    print("プレイヤー1の持ち金は{}円です".format(minus_sum1))
    print("プレイヤー2の持ち金は{}円です".format(sum2))
  else:
    sum1=player(sum1,money1)
    print("プレイヤー1の持ち金は{}円です".format(sum1))
    print("プレイヤー2の持ち金は{}円です".format(sum2))

  u=card_draw(card_list)
  card_list=u[0]
  card_draw2=u[1]
  money2=u[2]
  sum1=another_player(sum1,money2)
  print("プレイヤー2が{}のカードを引きました".format(card_draw2[0]))
  print("プレイヤー1はプレイヤー2に{}円渡します".format(money2))
  if sum1<0:
    minus_sum2=money2+sum1
    print("プレイヤー2はプレイヤー1に{}円借金です".format((-1)*sum1))
    print("プレイヤー1の持ち金は{}円です".format(sum1))
    print("プレイヤー2の持ち金は{}円です".format(minus_sum2))
  else:
    sum2=player(sum2,money2)
    print("プレイヤー1の持ち金は{}円です".format(sum1))
    print("プレイヤー2の持ち金は{}円です".format(sum2))

def compare(total1,total2):
  if total1==total2:
    print("プレイヤー1とプレイヤー2の持ち金は同じで{}円なので引き分けです".format(total1))
  elif total1>total2:
    print("プレイヤー1の持ち金は{}で、プレイヤー2の持ち金は{}でプレイヤー1の持ち金の方が多いのでプレイヤー1の勝ちです".format(total1,total2))
    if total2<0:
          print("プレイヤー2はプレイヤー1に{}円借金です".format((-1)*total2))
  elif total1<total2:
    print("プレイヤー1の持ち金は{}で、プレイヤー2の持ち金は{}でプレイヤー2の持ち金の方が多いのでプレイヤー2の勝ちです".format(total1,total2))
    if total1<0:
          print("プレイヤー1はプレイヤー2に{}円借金です".format((-1)*total1))

compare(sum1,sum2)
