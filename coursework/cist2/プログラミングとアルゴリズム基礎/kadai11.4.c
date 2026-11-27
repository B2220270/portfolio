#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct Seiseki {
    char *name;
    float score;
    struct Seiseki *next;
};

struct Seiseki * input();
void output_students(struct Seiseki *);
void ave_calc(struct Seiseki *);

int main( ) {
    struct Seiseki *s;
 
    s = input();
    output_students(s);
    ave_calc(s);

    return 0;
}

struct Seiseki *
input() {
    char buf[100];
    struct Seiseki *first = NULL, *new;
  
    while (1) {
      printf("Name = ");
      scanf("%s", buf);
      if (strcmp(buf, "end") == 0) {
        break;
      }
      new = (struct Seiseki *)malloc(sizeof(struct Seiseki));
      new->name = (char *)malloc(sizeof(char) * (strlen(buf) + 1));
      strcpy(new->name, buf);
    
      printf("Score = ");
      scanf("%f", &(new->score));

      new->next = first;
      first = new;
    }
    return first;
}

void output_students(struct Seiseki *start){
    struct Seiseki *p;

    for (p = start; p != NULL; p = p->next){
      printf("%sの点数は%.0f\n", p->name, p->score);
    }
}

void ave_calc(struct Seiseki *a){
    struct Seiseki *p;
    int num=0,sum=0;
    float ave;

    for(p=a;p!=NULL;p=p->next){
        num=num+1;
        sum=sum+(p->score);
    }

    ave=(float)sum/(float)num;
    printf("平均点は%f",ave);
}

//理由：新たなデータを追加するときに、追加データを格納するための構造体の領域確保(malloc)し、その先頭アドレスをポインタ型変数newに書き込んでおり、その領域に追加するデータを書き込み、そのあと43，44の操作を行っているため、データが列の一番手前に追加される。これより、出力するときは一番手前から順に出力されるため、入力順と逆順に出力される。