#include<stdio.h>
#include<stdlib.h>
#include<time.h>
#define N 1000
main(){
    int i,a[N],sum,max,n;
    float ave;
    max=a[0];
    sum=0;
    printf("input number of students in Class=",n);
    scanf("%d",&n);
    if(n>N){
        return 0;
    }
    srand(time(NULL));
    for(i=1;i<=n;i++){
        a[i]=rand()%101;
        printf("input point of Student%d=%d\n",i,a[i]);
        sum=sum+a[i];
        if(max<a[i]){
            max=a[i];
        }
    }
    ave=(float)sum/n;
    printf("Average point=%f\n",ave);
    printf("Max point=%d\n",max);
    }