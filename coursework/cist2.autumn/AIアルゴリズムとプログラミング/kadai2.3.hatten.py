# %%
list1 =[]

def insert_num(num):
  list1.append(num)
  list1.sort()

def view():
  print(list1)

def delete_head():
  del list1[0]

def delete_all():
  list1.clear()

def delete_value(data):
  list1.remove(data)


insert_num(3)
insert_num(1)
insert_num(4)
insert_num(2)
view()
delete_head()
view()
delete_value(3)
view()
delete_all()
view()
