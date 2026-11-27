#include<stdio.h>
#include<math.h>

float input();
float pi();
float circle(float,float);
float area(float,float);
void output(float);

int main(){
    float r,l,s,p;
    printf("半径:");
    r=input();
    p=pi();
    l=circle(r,p);
    s=area(r,p);
    printf("円周:");
    output(l);
    printf("面積:");
    output(s);
    return 0;
}

float input(){
    float n;
    scanf("%f",&n);
    return n;
}

float pi(){
    float m;
    m=atan(1.0)*4;
    return m;
}

float circle(float r,float p){
    float circle;
    circle=2*r*p;
    return circle;
}

float area(float r,float p){
    float area;
    area=r*r*p;
    return area;
}

void output(float n){
    printf("%f\n",n);
    return;
}