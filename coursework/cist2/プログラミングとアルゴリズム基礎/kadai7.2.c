#include<stdio.h>

int main(){
    int a[5],i;
    int *pa;

    pa=&a;
    for(i=0;i<=4;i++){
        printf("a[%d]=",i);
        scanf("%d",pa+i);
    }
    for(i=0;i<=4;i++){
        printf("a[%d]=%d\n",i,*(pa+i));
    }
    return 0;
}