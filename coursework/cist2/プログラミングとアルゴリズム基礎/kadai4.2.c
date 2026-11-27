#include<stdio.h>
void main(){
    float v,h;
    float s,l;

    printf("縦の長さを入力してください：");
    scanf("%f",&v);
    printf("横の長さを入力してください：");
    scanf("%f",&h);

    s=v*h;
    l=(v+h)*2;
    
    printf("面積：%f\n",s);    
    printf("周の長さ：%f",l);    
}