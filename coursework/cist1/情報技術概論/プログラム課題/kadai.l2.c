#include<stdio.h>
#include<stdlib.h>
main(){
    int a,b,c;

    printf("分解する整数：",a);
    scanf("%d",&a);
    
    for(b=2;b<=a;b++){
        for(c=0;a%b==0;c++){
            a=a/b;
        }
        if(c==0){
            continue;
        }
        printf("素因数：%d\n",b);
        printf("乗数：%d\n",c);
    }
    return 0;
}