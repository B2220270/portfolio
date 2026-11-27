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