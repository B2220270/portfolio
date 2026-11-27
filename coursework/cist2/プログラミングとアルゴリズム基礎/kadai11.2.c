#include<stdio.h>
#include <stdlib.h>
#include <string.h>

struct Seiseki{
    char *name;
    float score;
};

int input(struct Seiseki *);
float average(struct Seiseki *,int);
void output_students(struct Seiseki *,int);
void output_average(float);
void max(struct Seiseki *,int);
void output_max(struct Seiseki *);

int main( ) {
    struct Seiseki A[100];
    int n;
    float ave;
    n=input(A);
    ave=average(A,n);
    output_students(A,n);
    output_average(ave);
    max(A,n);
    output_max(A);
    
    return 0;
}

int input(struct Seiseki *a) {
    int i = 0;
    char buf[100];
  
    while (1) {
      printf("Name = ");
      scanf("%s", buf);
      if (strcmp(buf, "end") == 0) {
        break;
      }
      
      (a+i)->name = (char *)malloc(sizeof(char) * (strlen(buf) + 1));
      
      strcpy((a+i)->name, buf);
      printf("Score = ");
      scanf("%f", &(a+i)->score);
      i++;
    }
    return i;
}

float average(struct Seiseki *a,int num) {
    int i;
    float sum=0;

    for(i=0; i<num; i++){
      sum = sum + ((a+i)->score);
    }
    return sum / (float)num;
}      

void output_students(struct Seiseki *a,int num){
    int i;
    for (i = 0; i<num; i++){
      printf("%sの点数は%.0f\n", (a+i)->name,(a+i)->score);
    }
}

void output_average(float ave){
    printf("平均点は%.1fである\n", ave);
}

void max(struct Seiseki *a,int num){
    int i;
    for(i=0;i<num;i++){
        if(a->score<(a+i)->score){
            a->score=(a+i)->score;
            a->name=(a+i)->name;
        }
    }
}

void output_max(struct Seiseki *a){
    printf("最大得点の学生は%sで、%f点である。",a->name,a->score);
}