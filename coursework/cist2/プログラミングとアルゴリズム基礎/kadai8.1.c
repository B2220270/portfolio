#include<stdio.h>

void input(float*);
void calc(float*,float*,float*);

int main(void){
    float r,l,s;
    input(&r);
    calc(&r,&l,&s);
    printf("circle=%f\n",l);
    printf("area=%f\n",s);

    return 0;
}

void input(float *pr){
    printf("Input radious:");
    scanf("%f",pr);
}

void calc(float *pr,float *pl,float *ps){
    *pl=3.14**pr*2;
    *ps=3.14**pr**pr;
    return;
}