#include<stdio.h>

int input();
int bekijo(int,int);
void output(int);

int main(){
    int a,n,answer;
    printf("a=");
    a=input();
    printf("n=");
    n=input();
    answer=bekijo(a,n);
    printf("Answer=");
    output(answer);
    return 0;
}

int input(){
    int x;
    scanf("%d",&x);
    return x;
}

int bekijo(int a,int n){
    int ans,i;
    ans=1;
    for(i=1;i<=n;i++){
        ans=ans*a;
    }
    return ans;
}

void output(int answer){
    printf("%d",answer);
    return;
}