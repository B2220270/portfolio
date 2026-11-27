# %%
import numpy as np
from IPython.display import clear_output
import time
import random
from collections import deque

class MazeSearch():
  def __init__(self, locate, goal, view_map):
    self.goal = goal
    self.initial_map = view_map
    self.initial_locate = locate
    self.view_map = np.array(self.initial_map)
    self.locate = tuple(self.initial_locate)
    self.queue = deque([(self.locate[0],self.locate[1],0)])
    self.visited =set()

  def search (self, x, y, cost):
    x, y = int(x), int(y)
    Ex, Ey = self.goal #ゴール地点
    cost += 1

    if (x, y)==self.goal:
      return
    if (x, y)==self.locate or self.view_map[y][x] != 1:
      self.view_map[y][x] = 1
      self.view()

    #優先順位：右上左下
    directions = [(1,0),(0,-1),(-1,0),(0,1)]
    for dx,dy in directions:
      nx,ny = x+dx,y+dy
      if 0 <= nx < len(self.view_map[0]) and 0 <= ny < len(self.view_map[0]) and (nx,ny) not in self.visited and self.view_map[ny][nx] == 0:
        self.queue.append((nx,ny,cost))
        self.visited.add((nx,ny)) #探索済みとして追加（A*ではクローズドリスト）

  def run(self):
    x, y = self.locate
    gx,gy = self.goal
    self.visited.add((x,y))

    while self.queue:
      x,y,cost = self.queue.popleft()
      self.search(x,y,cost)

    print("goal")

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
      #time.sleep(1)
      input()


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
