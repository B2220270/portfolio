#include<stdio.h>
main(){
    int a,b,c,d;
    while(1){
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
        printf("もう一度行いますか？　１：はい　２：いいえ→",d);
        scanf("%d",&d);
        if(d==2)break;
        else if(d!=1&&d!=2){
            printf("無効な数字です");
            return 0;
        }
    }
    return 0;
}