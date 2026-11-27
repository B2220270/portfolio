#include<stdio.h>

int main(){
    int i=2,number;

    printf("整数を入力");
    scanf("%d",&number);

    if(number<=1){
        printf("素数ではない");
        return 0;
    }

    while(i<=number/2){
        if(number%i==0){
            printf("素数ではない");
            return 0;
        }    
        i++;
    }
    
    printf("素数である");
    return 0;
}