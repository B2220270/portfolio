/*
(1) スタック上で-1倍をするunary_minus()を実装しなさい。関数unary_minusの仕様は、次の通りとする。
(関数unary_minus()の仕様)
* unary_minus()は引数なし、戻り値なし。
* スタックから値を上から1つとりだし、-1倍し、その結果をスタックに置く。

(2) main関数では、一連のpush,pop,add,mult,unary_minus の呼び出しからなる列を用いて、3-4*2を計算し、その結果を表示しなさい。（-5が表示されるはずである。）また、各ステップにおいて、show_stack()を呼び出すことで、スタックの状態を表示し、その変化を説明しなさい。
*/

#include<stdio.h>

#define MAX 20

int top = -1;
int array[MAX];

void push(int);
int pop(void);
void add(void);
void mult(void);
void unary_minus(void);
void show_stack(void);

int main()
{
  //(2)

  return 0;
}

void push(int x){
  if (top < MAX-1) {
    top++;
    array[top] = x;
  } else {
    printf("can't push, stack is full\n");
  }    
}

int pop(void){
  if (top >= 0) {
    top--;
    return array[top+1];
  } else {
    printf("can't pop, stack is empty\n");
    return -1;
  }
}

void add(void){
  int r1,r2;

  r1 = pop();
  r2 = pop();
  push(r1+r2);
}

void mult(void){
  int r1,r2;

  r1 = pop();
  r2 = pop();
  push(r1*r2);
}

void unary_minus(void){
  // (1)
}

void show_stack(void){
  int i;
  
  for (i = 0; i <= top; i++) {
    printf("%d ", array[i]);
  }
  printf("\n");
}
