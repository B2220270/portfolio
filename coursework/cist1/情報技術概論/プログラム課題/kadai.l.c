#include<stdio.h>
#include<stdlib.h>
#include<time.h>
main(){
    int a,b,c;

    srand(time(NULL));
    a=rand();
    printf("分解する整数：%d\n",rand());
    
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