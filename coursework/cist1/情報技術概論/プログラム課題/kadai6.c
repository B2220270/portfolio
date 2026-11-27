#include<stdio.h>
main(){
    int i,j,sum;
    float ave;
    j=1;
    sum=0;
    while(1){
        printf("Input number%d=",j);
        scanf("%d",&i);
        if(i<0)break;
        sum=sum+i;
        j=j+1;
    }
    ave=(float)sum/(float)(j-1);
    printf("Average=%f",ave);
}