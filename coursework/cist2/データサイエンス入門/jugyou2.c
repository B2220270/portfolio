#include<stdio.h>
int main(){
    float x,y,z;
    printf("縦の長さ：");
    scanf("%f",&x);

    printf("横の長さ：");
    scanf("%f",&y);

    z=x*y;
    printf("面積：%f",z);
    return 0;

}