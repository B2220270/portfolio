#include<stdio.h>

int main(){
    int i;
    char *pstr[4]={"TARO","HANAKO","KEN","JIN"};
    for(i=0;i<4;i++){
        printf("%s\n",pstr[i]);
    }
    printf("%c%c%c\n",*pstr[0],*(pstr[0]+1),*(pstr[0]+2));
}