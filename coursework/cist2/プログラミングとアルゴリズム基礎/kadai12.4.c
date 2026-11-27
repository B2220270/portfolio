#include<stdio.h>
#define MAX 10

int top=-1,array[10];

void push(int);
int pop();
void show_stack();
void add();
void mult();

int main(){
    int a;
    push(2);
    show_stack();
    push(3);
    show_stack();
    push(4);
    show_stack();
    mult();
    show_stack();
    push(5);
    show_stack();
    push(6);
    show_stack();
    mult();
    show_stack();
    add();
    show_stack();
    mult();
    show_stack();
    a=pop();
    printf("取り出した値：%d\n",a);
}

void push(int x){
   if(top+1<MAX){
    top++;
    array[top]=x;
   }
   else{
    printf("error\n");
   }
   return;
}

int pop(){
    int ret=-1;
    if(top>=0){
        ret=array[top];
        top--;
    }
    else{
        printf("error\n");
    }
    return ret;
}

void show_stack(){
    int i;
    for(i=0;i<=top;i++){
        printf("%d ",array[i]);
    }
    printf("\n");
}

void add(){
    int  a=pop(),b=pop();
    push(a+b);
}

void mult(){
    int  a=pop(),b=pop();
    push(a*b);
}