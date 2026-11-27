# %%
class Seiseki:
  def __init__(self,name,japanese,math,english):
    self.name = name
    self.japanese = japanese
    self.math = math
    self.english = english


# %%
import pandas as pd

def getSeiseki():
  data = pd.read_csv('data.csv')
  seiseki_list = []
  for i in range(len(data)):
    seiseki = Seiseki(data.name[i],data.japanese[i],data.math[i],data.english[i])
    seiseki_list.append(seiseki)
  return seiseki_list


# %%
def view(seiseki):
  for student in seiseki:
    print('{} {} {} {}'.format(student.name,student.japanese,student.math,student.english))


# %%
def bubble_sort(seiseki):
  for i in range(len(seiseki)-1):
    for j in range(len(seiseki)-1-i):
      if seiseki[j].japanese < seiseki[j+1].japanese:
        seiseki[j],seiseki[j+1] = seiseki[j+1],seiseki[j]


# %%
seiseki = getSeiseki()

print("---------- origin ----------\n")
view(seiseki)

bubble_sort(seiseki)

print("\n---------- sorted ----------\n")
view(seiseki)
