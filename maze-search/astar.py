# %%
import random
import numpy as np
from IPython.display import clear_output

class MazeSearch():
  #インスタンスの初期化
  def __init__(self, locate, goal, view_map):
    self.goal = goal
    self.initial_map = view_map
    self.initial_locate = locate
    self.view_map = np.array(self.initial_map)
    self.locate = tuple(self.initial_locate)
    self.open_list = np.array([[99,0,0,0]])
    self.closed_list = [(0, self.locate[0], self.locate[1], 0)]

  #探索
  def search (self, x, y, cost):
    #ゴール地点とキャラクターの位置
    x, y = int(x), int(y)
    Ex, Ey = self.goal #ゴール地点
    cost += 1
    if (x, y)==self.goal:
      return
    if (x, y)==self.locate or self.view_map[y][x] != 1:
      self.view_map[y][x] = 1
      self.view()

    n = []

    #優先順位：右上左下
    #マンハッタン距離をヒューリスティックとして使用
    if self.view_map[y][x+1]==0: #右
      n.append([abs(y - Ey) + abs(x + 1 - Ex) + cost, x+1, y, cost])
    if self.view_map[y-1][x]==0: #上
      n.append([abs(y - 1 - Ey) + abs(x - Ex) + cost, x, y-1, cost])
    if self.view_map[y][x-1]==0: #左
      n.append([abs(y - Ey) + abs(x - 1 - Ex) + cost, x-1, y, cost])
    if self.view_map[y+1][x]==0: #下
      n.append([abs(y + 1 - Ey) + abs(x - Ex) + cost, x, y+1, cost])

    n = np.array(n)

    #オープンリストとクローズリストの更新
    if n.size > 0:
      if cost == 1 or self.open_list.size == 0:
        self.open_list = n
      else:
        for open_node in self.open_list:
          for i, node in enumerate(n):
            if np.array_equal(open_node, node):
              n = np.delete(n, i, 0)
        self.open_list = np.concatenate([self.open_list, n])
      self.open_list = self.open_list[np.argsort(self.open_list[:, 0])]
      self.open_list = self.open_list.tolist()

    score, x, y, cost = self.open_list.pop(0)
    x, y = int(x), int(y)
    self.open_list = np.array(self.open_list)
    self.closed_list.append((score, x, y, cost))
    self.search(x, y, cost)

  #実行
  def run(self):
    x, y = self.locate
    self.search(x, y, 0)
    goal_route = self.get_goal_route()
    self.view_map = np.array(self.initial_map)
    for route in goal_route:
      _, x, y, _ = route
      self.view_map[y][x] = 1
      self.view(on_stop=False)
    print("goal")

  #表示
  def view(self, on_stop=True):
    clear_output()
    for y, row in enumerate(self.view_map):
      for x, item in enumerate(row):
        if (x, y)==self.goal:
          print("G ", end="")
        elif item == 0:
          print("  ", end="")
        elif item == 1:
          print("o ", end="")
        elif item == 2:
          print("[]", end="")
      print(" ")
    print(" ")
    if on_stop:
      input()

  #経路取得
  def get_goal_route(self):
    goal_route = []
    for i in reversed(self.closed_list):
      if len(goal_route) > 0:
        if goal_route[0][3] - i[3] == 1 and abs(goal_route[0][1]-i[1])+abs(goal_route[0][2]-i[2]) == 1:
          goal_route.insert(0, i)
      else:
        goal_route.append(i)
    return goal_route


# %%
locate = (1, 1)
view_map = [
[2, 2, 2, 2, 2, 2, 2, 2, 2],
[2, 0, 0, 0, 2, 0, 0, 0, 2],
[2, 2, 2, 0, 2, 0, 2, 2, 2],
[2, 0, 2, 0, 0, 0, 0, 0, 2],
[2, 0, 2, 0, 2, 2, 2, 0, 2],
[2, 0, 0, 0, 0, 0, 2, 0, 2],
[2, 0, 2, 2, 0, 2, 2, 0, 2],
[2, 0, 2, 0, 0, 0, 0, 0, 2],
[2, 2, 2, 2, 2, 2, 2, 2, 2]
]

g = random.randint(0,4)
if g==0:
  goal = (7, 1)
elif g==1:
  goal = (5, 5)
elif g==2:
  goal = (3, 7)
elif g==3:
  goal = (1, 3)
elif g==4:
  goal = (1, 7)

maze_search = MazeSearch(locate, goal, view_map)
maze_search.run()
