#include<stdio.h>

int main(){
    int n,m,i,ans;

    printf("nを入力：");
    scanf("%d",&n);
    printf("mを入力：");
    scanf("%d",&m);

    for(i=1;i<=n;i++){
        if(n%i==0 && m%i==0){
            ans=i;
        }
    }
    printf("最大公約数は：%d",ans);
    return 0;
}