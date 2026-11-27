#include<stdio.h>
#define MAX 10

int top=-1,array[10];

void push(int);
int pop();
void show_stack();

int main(){
    int a,b,c;
    push(20);
    show_stack();
    push(30);
    show_stack();
    push(40);
    show_stack();
    a=pop();
    printf("取り出した値：%d\n",a);
    show_stack();
    b=pop();
    printf("取り出した値：%d\n",b);
    show_stack();
    c=pop();
    printf("取り出した値：%d\n",c);
    show_stack();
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