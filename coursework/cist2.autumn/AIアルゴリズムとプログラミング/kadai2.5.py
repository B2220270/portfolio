# %%
#課題2
class Node:
  def __init__(self,data):
    self.data = data
    self.left =None
    self.right =None

#課題3
def newNode(node,data):
  nNode = Node(data)
  return nNode


# %%
#課題4
def insert(data):
  nNode = Node(data)
  global root
  if root == None:
    root = nNode
    return
  insertProc(root,nNode)

def insertProc(node,nNode):
  if nNode.data < node.data:

    if node.left == None:
      node.left = nNode
    else:
      insertProc(node.left,nNode)
  else:
    if node.right == None:
      node.right = nNode
    else:
      insertProc(node.right,nNode)

#課題5
def view(itr):
  if itr.left != None:
    view(itr.left)
  print(str(itr.data) + "\n")
  if itr.right != None:
    view(itr.right)


# %%
root = None

insert(4)
insert(5)
insert(2)
insert(1)
insert(7)
insert(6)
insert(3)

view(root)


# %%
#発展課題
import random

def agent(node,data):
  if data == node.data:
    return 1
  elif data < node.data:
    if node.left == None:
      return 0
    else:
      return agent(node.left,data)
  else:
    if node.right == None:
      return 0
    else:
      return agent(node.right,data)

root = None

for i in range(7):
  n = random.randint(0,20)
  if root == None or agent(root,n) == 0:
    insert(n)

view(root)

n = int(input("Do you know ?:"))

if agent(root,n) == 1:
  print("I know")
else:
  print("I don't know")
