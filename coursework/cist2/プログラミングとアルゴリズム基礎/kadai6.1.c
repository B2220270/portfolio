#include<stdio.h>
#define N 1000

int a[N],flag=0;

int input_students();
float average(int);
float max(int);
float min(int);
void output(float);

void main(){
    int n;
    float heikin,saidai,saisyou;
    n=input_students();
    if(flag==1){
        return;
    }

    heikin=average(n);
    saidai=max(n);
    saisyou=min(n);
    printf("平均点：");
    output(heikin);
    printf("最大得点：");
    output(saidai);
    printf("最小得点：");
    output(saisyou);
}

int input_students(){
    int i,x;
    printf("生徒数を入力：");
    scanf("%d",&x);

    for(i=0;i<x;i++){
        printf("%d人目の点数を入力：",i+1);
        scanf("%d",&a[i]);
        if(a[i]<0||a[i]>=101){
            printf("error\n");
            flag=1;
            break;
        }
    }
    return x;
}

float average(int n){
    int i,sum;
    float ave;
    sum=0;
    for(i=0;i<n;i++){
        sum=sum+a[i];
    }
    ave=(float)sum/(float)n;
    return ave;
}

float max(int n){
    int i;
    float max;
    max=0;
    for(i=0;i<n;i++){
        if(max<a[i]){
            max=a[i];
        }
    }
    return max;
}

float min(int n){
    int i;
    float min;
    min=100;
    for(i=0;i<n;i++){
        if(min>a[i]){
            min=a[i];
        }
    }
    return min;
}

void output(float y){
    printf("%f\n",y);
}