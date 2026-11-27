# %%
# 今回ソートの対象とするリスト
array = [5, 4, 3, 8, 6, 7, 2, 1]
size = len(array)


# %%
def view():
  for a in array:
    print(f"{a} ", end="")
  print()


# %%
def quick_sort(left: int, right: int):
  # ここに表示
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
  view()
  quick_sort(left,j-1)
  quick_sort(j+1,right)


# %%
view()
quick_sort(0, size-1)
view()


# %%
a = [2, 4, 3, 6, 1, 5]

a.sort()  # 基本（昇順）
print(a)

a.sort(reverse=True)  # 降順
print(a)


# %%
b = sorted(a)
print(f"a {a}")
print(f"b {b}")
