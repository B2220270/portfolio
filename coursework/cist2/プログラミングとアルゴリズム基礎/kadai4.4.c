#include<stdio.h>

float input(char*);
float calcs(float,float);
float calcl(float,float);
void output(float);

void main(){
    float v,h,s,l;
    v=input("縦の長さを入力してください：");
    h=input("横の長さを入力してください：");
    s=calcs(v,h);
    l=calcl(v,h);
    printf("面積：",s);
    output(s);
    printf("周の長さ：",l);
    output(l);
}

float input(char *c){
    float x;
    printf("%s",c);
    scanf("%f",&x);
    return x;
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

void output(float b){
    printf("%f\n",b);
    return;
}