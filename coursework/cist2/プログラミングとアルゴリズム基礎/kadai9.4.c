#include<stdio.h>
#include<stdlib.h>
#include<string.h>
void input(char*p[]);
void dic(char*p[]);
void output(char*p[]);
void output_dic(char*pa,char*pb);

int main(){
    char *p[5];

    input(p);
    output(p);
    dic(p);
    output_dic(p[0],p[4]);

    return 0;
}

void input(char *p[]){
    int i;
    char buf[100];
    for(i=0;i<5;i++){
        printf("Input Name:");
        scanf("%s",buf);
        p[i]=(char*)malloc(sizeof(char)*(strlen(buf)+1));
        strcpy(p[i],buf);
    }
}

void output(char *p[]){
    int i;
    for(i=0;i<5;i++){
        printf("%s\n",p[i]);
    }
}

void dic(char *p[]){
    int i;
    for(i=0;i<5;i++){
        if(strcmp(p[0],p[i])>0){
            p[0]=p[i];
        }
        if(strcmp(p[4],p[i])<0){
            p[4]=p[i];
        }
    }
}

void output_dic(char *pa,char *pb){
    printf("辞書順最大の文字列：%s\n辞書順最小の文字列：%s",pa,pb);
}
