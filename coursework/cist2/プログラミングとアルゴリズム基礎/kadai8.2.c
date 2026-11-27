#include<stdio.h>

void input(int*,float*);
float average(int*,float*);
float variance(int*,float*);
void output(int*,float*);
void output_str(char*,float);

int main(){
    float a[1000];
    float var;
    int n;

    input(&n,a);
    var=variance(&n,a);
    output(&n,a);
    output_str("分散",var);
    return 0;
}

void input(int *pn,float *pa){
    int i;
    printf("Input Number=");
    scanf("%d",pn);
    for(i=0;i<*pn;i++){
        printf("Input Data=");
        scanf("%f",pa+i);
    }
    return;
}

float variance(int *pn,float *pa){
    int i;
    float av;
    float sum=0.0;
    float var;

    av=average(pn,pa);
    for(i=0;i<*pn;i++){
        sum=(*(pa+i)-av)*(*(pa+i)-av)+sum;
    }
    var=sum/(float)(*pn);

    return var;
}

float average(int *pn,float *pa){
    int i;
    float sum=0.0;
    float av;
    for(i=0;i<*pn;i++){
        sum=sum+*(pa+i);
        av=sum/(float)(*pn);
    }

    return av;
}

void output(int *pn,float *pa){
    int i;
    for(i=0;i<*pn;i++){
        printf("a[%d]=%f\n",i,*(pa+i));
    }

    return;
}

void output_str(char *str,float var){
    
    printf("%s%f",str,var);

    return;
}