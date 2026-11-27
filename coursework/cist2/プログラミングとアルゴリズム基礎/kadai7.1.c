#include<stdio.h>

int main(){
    float r,l;
    float *pr,*pl;

    pr=&r;
    pl=&l;

    printf("半径の長さ：");
    scanf("%f",pr);
    *pl=2**pr*3.14;
    printf("周の長さ：%f",*pl);

    return 0;
}