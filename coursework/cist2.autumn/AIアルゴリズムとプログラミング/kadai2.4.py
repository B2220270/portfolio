# %%
#課題１
def f(n):
  if n==0:
    return 1
  return n*f(n-1)


# %%
#課題２
def fibonacci(n):
  if n==0:
    return 0
  else:
    if n==1:
      return 1
    else:
      return fibonacci(n-1)+fibonacci(n-2)


# %%
from os import major
#課題３
def gcd(n,m):
  if n <= m:
    x = n
    n = m
    m = x
  s = n%m
  if s==0:
    #print("最大公約数：{}".format(m))
    return m
  else:
    n = m
    m = s
    return gcd(n,m)


# %%
#課題４
def lcm(n,m):
  g = gcd(n,m)
  l = n*m/g
  return l


# %%
#課題５
def main():
  n = 5
  value = f(n)
  print(f'f({n}) = {value}')

  n = 20
  value = fibonacci(n)
  print(f'fibonacci({n}) = {value}')

  n = 105
  m = 77
  value = gcd(n,m)
  print(f'gcd({n},{m}) = {value}')

  value = lcm(n,m)
  print(f'lcm({n},{m}) = {value}')

main()


# %%
#発展課題
d_list = []
n_list = []

def main():
  for i in range(2):
    d_num = int(input("denominator{} = ".format(i+1)))
    n_num = int(input("numerator{} = ".format(i+1)))
    yakubun(d_num,n_num)
    print("Answer{} = {}/{}".format(i+1,n_list[i],d_list[i]))
  add()
  print("Answer1 + Answer2 = {}/{}".format(n_list[2],d_list[2]))

def yakubun(d,n):
  m = gcd(d,n)
  d_list.append(int(d/m))
  n_list.append(int(n/m))

def add():
  l = lcm(d_list[0],d_list[1])
  k = n_list[0]*l/d_list[0] + n_list[1]*l/d_list[1]
  yakubun(l,k)

main()


# %%
#発展課題1
from fractions import Fraction

d = []
n = []

for i in range(2):
  d_num = int(input("denominator{} = ".format(i+1)))
  n_num = int(input("numerator{} = ".format(i+1)))
  d.append(d_num)
  n.append(n_num)
  print("Answer1 = {}".format(Fraction(n[i],d[i])))

print("Answer1 + Answer2 = {}".format(Fraction(n[0],d[0])+Fraction(n[1],d[1])))


# %%
#発展課2
from fractions import Fraction

d = []
n = []

def Input(i):
  if i==3:
    return
  else:
    d_num = int(input("denominator{} = ".format(i)))
    n_num = int(input("numerator{} = ".format(i)))
    m = gcd(d_num,n_num)
    d.append(int(d_num))
    n.append(int(n_num))
    print("Answer{} = {}".format(i,Fraction(n[i-1],d[i-1])))
    return Input(i+1)

i = 1
Input(i)

print("Answer1 + Answer2 = {}".format(Fraction(n[0],d[0])+Fraction(n[1],d[1])))
