# %%
list1 =[]

def insert_num(num):
    list1.append(num)
    list1.sort()

def view():
    for i in list1:
      print(i)

insert_num(3)
insert_num(1)
insert_num(4)
insert_num(2)
view()


# %%
list2 =[]

def insert_word(word):
    list2.append(word)
    list2.sort()

def view():
    for i in list2:
      print(i)

insert_word("Berry")
insert_word("Apple")
insert_word("Orange")
insert_word("Banana")
view()
