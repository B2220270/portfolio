#include<stdio.h>
#include<stdlib.h>
#include<time.h>
main(){
    int x,y,z;
    while(1){
        srand(time(NULL));
        x=rand()%3;
        printf("手を入れてください。(グーは0、パーは1、チョキは2)",y);
        scanf("%d",&y);
        if(y==3)break;
        if(x==0){
            printf("コンピュータはグーです。");
        }
        else if(x==1){
            printf("コンピュータはパーです。");
        }
        else{
            printf("コンピュータはチョキです。");
        }
        z=(x-y+3)%3;
        printf("\n");
        if(z==0){
            printf("あいこになりました。");
        }
        else if(z==1){
            printf("あなたの負けです。");
        }
        else{
            printf("あなたの勝ちです。");
        }
        printf("\n");
        }

}