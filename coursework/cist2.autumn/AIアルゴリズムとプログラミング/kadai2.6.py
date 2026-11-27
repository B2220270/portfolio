# %%
#課題1

#配列の大きさ
max_x = 10
max_y = 10

#キャラクタのいる座標
Nx = 1
Ny = 1

#ゴール地点の座標
Ex = 5
Ey = 8

#ゴール地点を見つけたかどうかのフラグ
success = 0

m = [[2,2,2,2,2,2,2,2,2,2],[2,0,0,0,0,0,0,0,0,2],[2,0,2,2,2,2,2,2,0,2],[2,0,0,2,0,2,0,2,2,2],[2,0,2,0,0,0,0,0,0,2],[2,0,0,0,2,0,2,2,2,2],[2,0,2,0,2,0,0,0,0,2],[2,0,2,0,2,2,2,2,0,2],[2,0,0,0,2,0,0,0,0,2],[2,2,2,2,2,2,2,2,2,2]]


# %%
#課題２
from IPython.display import clear_output

def view():
  clear_output()

  for i in range(max_y):
    for j in range(max_x):
      if i==Ny and j==Nx:
        print("A ",end="")
      elif i==Ey and j==Ex:
        print("@ ",end="")
      elif m[i][j] == 0:
        print("  ",end="")
      elif m[i][j] == 1:
        print("o ",end="")
      elif m[i][j] == 2:
        print("[]",end="")
    print(" ")
  print(" ")
  input()


# %%
#課題3
def visit(y,x):
  global Ny,Nx,success
  Ny = Ny+y
  Nx = Nx+x

  m[Ny][Nx] = 1
  view()

  if Ny==Ey and Nx==Ex:
    success = 1

  if success!=1 and m[Ny][Nx+1]==0:
    visit(0,+1)
  if success!=1 and m[Ny][Nx-1]==0:
    visit(0,-1)
  if success!=1 and m[Ny+1][Nx]==0:
    visit(+1,0)

  if success!=1 and m[Ny-1][Nx]==0:
    visit(-1,0)

  if success!=1:
    Ny = Ny-y
    Nx = Nx-x

    view()


# %%
#課題4
visit(0,0)

if success==1:
  print("ゴール\n")
else:
  print("出口は見つかりませんでした\n")


# %%
#発展課題
from IPython.display import clear_output
import random

Lv = int(input("Lv1～2を入力してください："))

Nx = 1
Ny = 1
success = 0

match Lv:
  case 1:
    max_x = 10
    max_y = 10
    m = [[2,2,2,2,2,2,2,2,2,2],[2,0,2,2,0,0,0,0,0,2],[2,0,0,2,0,2,2,2,0,2],[2,2,0,2,0,2,0,2,0,2],[2,0,0,2,0,2,0,2,0,2],[2,0,2,2,0,2,0,0,0,2],[2,0,0,0,0,0,2,2,0,2],[2,2,0,2,2,2,0,2,0,2],[2,0,0,2,0,0,0,0,0,2],[2,2,2,2,2,2,2,2,2,2]]
    num = random.randint(1,5)
    if num == 1:
      Ex = 1
      Ey = 8
    elif num == 2:
      Ex = 4
      Ey = 8
    elif num == 3:
      Ex = 5
      Ey = 6
    elif num == 4:
      Ex = 6
      Ey = 3
    elif num == 5:
      Ex = 6
      Ey = 7
  case 2:
    max_x = 15
    max_y = 15
    m = [[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],[2,0,0,2,2,0,0,0,0,0,0,0,0,0,2],[2,2,0,2,2,0,2,2,2,0,2,2,2,0,2],[2,0,0,2,2,0,0,0,2,2,0,0,0,0,2],[2,2,0,2,0,2,2,0,2,2,0,2,2,0,2],[2,2,0,0,0,0,0,0,2,2,0,0,2,0,2],[2,2,2,2,2,2,2,0,0,0,2,2,2,0,2],[2,0,0,0,0,0,0,0,2,0,0,0,0,0,2],[2,0,2,2,2,0,2,2,2,2,2,2,2,2,2],[2,0,2,2,2,2,2,0,0,0,0,0,0,0,2],[2,0,0,0,0,0,0,0,2,2,2,2,2,0,2],[2,2,0,2,2,2,2,2,0,0,0,2,0,0,2],[2,2,0,0,0,0,2,2,0,2,2,2,2,0,2],[2,2,2,2,2,0,0,2,0,0,0,0,0,0,2],[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]]
    num = random.randint(1,8)
    if num == 1:
      Ex = 1
      Ey = 3
    elif num == 2:
      Ex = 4
      Ey = 4
    elif num == 3:
      Ex = 5
      Ey = 8
    elif num == 4:
      Ex = 6
      Ey = 13
    elif num == 5:
      Ex = 9
      Ey = 2
    elif num == 6:
      Ex = 10
      Ey = 11
    elif num == 7:
      Ex = 11
      Ey = 5
    elif num == 8:
      Ex = 12
      Ey = 11

def view():
  clear_output()

  for i in range(max_y):
    for j in range(max_x):
      if i==Ny and j==Nx:
        print("A ",end="")
      elif i==Ey and j==Ex:
        print("@ ",end="")
      elif m[i][j] == 0:
        print("  ",end="")
      elif m[i][j] == 1:
        print("o ",end="")
      elif m[i][j] == 2:
        print("[]",end="")
    print(" ")
  print(" ")
  input()

def visit(y,x):
  global Ny,Nx,success
  Ny = Ny+y
  Nx = Nx+x

  m[Ny][Nx] = 1
  view()

  if Ny==Ey and Nx==Ex:
    success = 1

  if success!=1 and m[Ny][Nx+1]==0:
    visit(0,+1)
  if success!=1 and m[Ny][Nx-1]==0:
    visit(0,-1)
  if success!=1 and m[Ny-1][Nx]==0:
    visit(-1,0)
  if success!=1 and m[Ny+1][Nx]==0:
    visit(+1,0)

  if success!=1:
    Ny = Ny-y
    Nx = Nx-x

    view()

visit(0,0)

if success==1:
  print("ゴール\n")
else:
  print("出口は見つかりませんでした\n")
