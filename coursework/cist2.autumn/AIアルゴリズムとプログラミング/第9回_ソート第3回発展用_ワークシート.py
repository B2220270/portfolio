# %%
array = []


# %%
# バブルソート

def bubble_sort():
  for i in range(size):
    for j in range(size-i-1):
      if array[j] > array[j+1]:
        array[j], array[j+1] = array[j+1], array[j]


# %%
# ヒープソート

def heapDown(j, m):
  # 親に対する右の子が存在　かつ　親と左の子より右の子が大きい場合 親と右の子の要素を交換
  if 2*j+2 <= m and array[j] < array[2*j+2] and array[2*j+1] < array[2*j+2]:
    array[j], array[2*j+2] = array[2*j+2], array[j]
    heapDown(2*j+2, m)
  # 親に対する左の子が存在　かつ　親より左の子が大きい場合　親と左の子の要素を交換
  elif 2*j+1 <= m and array[j] < array[2*j+1]:
    array[j], array[2*j+1] = array[2*j+1], array[j]
    heapDown(2*j+1, m)

def heap(m):
  for i in range((m-1)//2, -1 ,-1):
    heapDown(i, m)

def heap_sort():
  m = size-1
  while m >= 1:
    heap(m)
    array[0], array[m] = array[m], array[0]
    m -= 1


# %%
# クイックソート

def quick_sort(left, right):
  #　ここにコピペ
  if right<=left:
    return
  i = left +1
  j = right
  while True:
    while(array[i] <= array[left] and i < right):
      i = i+1
    while(array[j] >= array[left] and j > left):
      j = j-1
    if i>=j:
      break
    else:
      array[i],array[j] = array[j],array[i]

  array[left],array[j] = array[j],array[left]

  quick_sort(left,j-1)
  quick_sort(j+1,right)


# %%
import random

def setArray(n):
  array.clear()  # arrayを空のリスト[]にする
  for i in range(n):
    array.append(random.randint(0,n))


# %%
import time


# %%
size = int(input("データ数を入力："))


# %%
setArray(size)
# array


# %%
tmp = array[:]

# バブルソートの時間計測
t1 = time.time()
bubble_sort()
time1 = time.time() - t1

array = tmp[:]

# ヒープソートの時間計測
t2 = time.time()
heap_sort()
time2 = time.time() - t2

array = tmp[:]

# クイックソートの時間計測
t3 = time.time()
quick_sort(0, size-1)
time3 = time.time() - t3

print(f"データ数: {size}個")
print(f"バブルソート　: {time1}s")
print(f"ヒープソート　: {time2}s")
print(f"クイックソート: {time3}s")
