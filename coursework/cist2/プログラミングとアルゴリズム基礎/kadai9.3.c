#include<stdio.h>
#include<stdlib.h>
#include<string.h>

int main(){
    char buf[100];
    char *p[5];
    int i;
    
    for(i=0;i<5;i++){
        printf("Input Name:");
        scanf("%s",buf);
        p[i]=(char*)malloc(sizeof(char)*(strlen(buf)+1));
        strcpy(p[i],buf);
    }
    for(i=0;i<5;i++){
        printf("%s\n",p[i]);
    }
    for(i=0;i<5;i++){
        if(strcmp(p[0],p[i])>0){
            p[0]=p[i];
        }
    }
    printf("%s",p[0]);
    return 0;
}