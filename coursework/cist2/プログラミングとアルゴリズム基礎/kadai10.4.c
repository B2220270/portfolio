#include<stdio.h>
#include<string.h>

struct Seiseki{
    int score;
    char name[10];
};

void input(struct Seiseki *);
void output(struct Seiseki *);

int main(){
    struct Seiseki s[3];
    input(s);
    output(s);

    return 0;
}

void input(struct Seiseki *s){
    int i;
    for(i=0;i<3;i++){
        printf("名前：");
        scanf("%s",&(s+i)->name);
        printf("点数：");
        scanf("%d",&(s+i)->score);
    }    
}

void output(struct Seiseki *s){
    int i;
    for(i=0;i<3;i++){
        printf("%sの点数は%dである。\n",(s+i)->name,(s+i)->score);
    }
}