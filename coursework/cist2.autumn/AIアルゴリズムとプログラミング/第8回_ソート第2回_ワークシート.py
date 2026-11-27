# %%
# 今回ソートの対象とするリスト
array = [4, 2, 6, 1, 3, 7, 5]
size = len(array)


# %%
def view():
  for a in array:
    print(f"{a} ", end="")
  print()


# %%
def heap(m):
  for i in range((m-1)//2, -1 ,-1):
    # j:親のインデックス
    j = i

    while True:
      # 親に対する右の子が存在 かつ 親と左の子より右の子が大きい場合 親と右の子の要素を交換
      if 2*j+2 < m and array[j] < array[2*j+2] and array[2*j+1] < array[2*j+2]:
        array[j], array[2*j+2] = array[2*j+2], array[j]
        j = 2*j+2
      # 親に対する左の子が存在 かつ 親より左の子が大きい場合 親と左の子の要素を交換
      elif 2*j+1 < m and array[j] < array[2*j+1]:
        array[j], array[2*j+1] = array[2*j+1], array[j]
        j = 2*j+1
      else:
        break

      view()
      #view_tree()


# %%
def heap_sort():
  m = size-1
  while m>=1:
    heap(m)
    array[0], array[m] = array[m], array[0]
    view()
    #view_tree()

    m = m-1


# %%
from IPython.display import clear_output


# %%
def view_tree():
  clear_output() # 画面のクリア
  i = 1
  while i <= size:
    for j in range(i):
      print(array[i-1+j], end=" ")
    print()
    i = 2**i
  input("input any key : ")


# %%
def heapDown(j, m):
  largest = j
  if 2*j+2 < m and array[largest] < array[2*j+2] and array[2*j+1] < array[2*j+2]:
    largest = 2*j+2
  elif 2*j+1 < m and array[largest] < array[2*j+1]:
    largest = 2*j+1
  else:
    return
  if largest != j:
    array[largest],array[j] = array[j],array[largest]
    heapDown(largest,m)

  view()


# %%
def heap(m):
  for i in range((m-1)//2, -1 ,-1):
    heapDown(i, m)


# %%
view()

#view_tree()
heap_sort()
