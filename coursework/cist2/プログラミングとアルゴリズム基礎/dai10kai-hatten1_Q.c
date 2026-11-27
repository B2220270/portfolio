次の手順でベクトルを計算できるプログラムを作成しなさい。
(1) 2次元ベクトルを構造体で表し、ベクトルのスカラー倍、2つのベクトルの和、2つのベクトルの内積を計算する関数をそれぞれ実装しなさい。
(2) main関数において、a=(1,2), b=(3,1)とし、(a+b)*(a-b)を求め、その値を表示しなさい。ここで、*は内積とする。

#include<stdio.h>

struct Vector {
     ???????? (1)

};

struct Vector scalar_mult(float, struct Vector);
struct Vector add(struct Vector, struct Vector);
float inner_product(struct Vector, struct Vector);

int main()
{
  struct Vector a, b;
 
   ????????? (2)
	
  return 0;
}

  
関数 ?????????  (1) 

