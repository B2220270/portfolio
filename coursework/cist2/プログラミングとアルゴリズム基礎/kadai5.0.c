#include<stdio.h>

float input();
float calcs(float,float);
float calcl(float,float);
void output(float);

int main(){
    float v,h,s,l;
    printf("縦：");
    v=input();
    printf("横：");
    h=input();
    s=calcs(v,h);
    l=calcl(v,h);
    printf("面積：");
    output(s);
    printf("周の長さ：");
    output(l);
    return 0;
}

float input(){
    float n;
    scanf("%f",&n);
    return n;
}

float calcs(float v,float h){
    float s;
    s=v*h;
    return s;
}

float calcl(float v,float h){
    float l;
    l=(v+h)*2;
    return l;
}

void output(float n){
    printf("%f\n",n);
    return;
}