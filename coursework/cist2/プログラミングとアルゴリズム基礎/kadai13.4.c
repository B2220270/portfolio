#include<stdio.h>
#define MAX 4

int array[4],tail=0,head=0,size=0;

void enqueue(int);
int dequeue();
void show_queue();
void unshift(int);

int main(){
    int a;
    enqueue(1);
    show_queue();
    enqueue(2);
    show_queue();
    enqueue(3);
    show_queue();
    enqueue(4);
    show_queue();
    dequeue();
    show_queue();
    dequeue();
    show_queue();
    dequeue();
    show_queue();
    a=dequeue();
    show_queue();
    enqueue(5);
    show_queue();
    enqueue(6);
    show_queue();
    enqueue(7);
    show_queue();
    unshift(a);
    show_queue();
}

void enqueue(int n){
    if(size==MAX){
        printf("キューが一杯です");
    }
    else{
        array[head]=n;
        head=head+1;
        if(head>3){
            head=0;
        }
        size=size+1;
    }
    return;
}

int dequeue(){
    int data=-1,i;
    if(size==0){
        printf("キューが空です");
    }
    else{ 
        data=array[tail];
        tail=tail+1;
        if(tail>3){
            tail=0;
        } 
        for(i=0;i<size-1;i++){
            array[i]=array[i+1];
        }
        size=size-1; 
    }
    return data;
}

void show_queue(){
    int i;
    for(i=0;i<size;i++){
        printf("%d ",array[i]);
    }
    printf("\n");
}

void unshift(int n){
    int i;
    for(i=size-1;i>=0;i--){
        array[i+1]=array[i];
    }
    array[0]=n;
    size=size+1;
}