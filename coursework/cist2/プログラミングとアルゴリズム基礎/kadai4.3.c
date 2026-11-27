#include<stdio.h>

float inputv();
float inputh();
float calcs(float,float);
float calcl(float,float);
void outputs(float);
void outputl(float);

void main(){
    float v,h,s,l;
    v=inputv();
    h=inputh();
    s=calcs(v,h);
    l=calcl(v,h);
    outputs(s);
    outputl(l);
}

float inputv(){
    float v;
    printf("縦の長さを入力してください：");
    scanf("%f",&v);
    return v;
}

float inputh(){
    float h;
    printf("横の長さを入力してください：");
    scanf("%f",&h);
    return h;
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

void outputs(float s){
    printf("面積：%f\n",s);
    return;
}

void outputl(float l){
    printf("周の長さ：%f\n",l);
    return;
}