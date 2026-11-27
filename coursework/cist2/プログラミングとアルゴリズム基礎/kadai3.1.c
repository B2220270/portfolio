#include<stdio.h>

int main(){
    int n,m,i,flag;
    printf("整数を入力：");
    scanf("%d",&m);

    for(n=2;n<=m;n++){
        flag=1;
        for(i=2;i<=n/2;i++){
            if(n%i==0){
                flag=0;
                break;
            }
        }
        if(flag==1){
            printf("%d ",n);
        }
    }
    return 0;
}