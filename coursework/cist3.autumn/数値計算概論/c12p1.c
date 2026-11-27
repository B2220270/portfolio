#include <math.h>
#include <stdio.h>

int main()
{
  int i,j,k;

  double a[4][4]={{1,2,1,1},{4,5,-2,4},{4,3,-3,1},{2,1,1,3}};
  double b[4]={-1, -7, -12, 2};
  double L[4][4];
  double U[4][4];
  double s;
  int N=4;  // 変数の数、行列の次元

  for(i=0; i < N; ++i){
    for(j=0; j < N; ++j){
      printf("%f ", a[i][j]); //配列aを行列風に表示
    }
    printf("\n");
  }
  printf("\n");

  for(i=0; i < N; ++i){
    for(j=0; j < N; ++j){
      L[i][j]=0; //Lの初期化
      U[i][j]=0; //Uの初期化
    }
  }

  for(i=0; i < N; ++i ){
    L[i][0]=a[i][0]/a[0][0];  //すぐにわかる項を決める。
    L[i][i]=1;
    U[0][i]=a[0][i];
  }

  for(j=1; j < N; ++j ){
    // 第 j 列について j 行成分まで U を求める
    for(i=0; i < j+1; ++i){
      U[i][j]=a[i][j]; // Uのij成分をaのij成分で初期化
      for(k=0; k < i; ++k){
	    U[i][j]=U[i][j]-L[i][k]*U[k][j];
      }
    }
    // 第 j 行について j+1 行成分から L を求める
    for(i=j+1; i < N; ++i){
      L[i][j]=a[i][j]/U[j][j]; // Lのij成分を初期化
      for(k=0; k < j; ++k){
        L[i][j]=L[i][j]-L[i][k]*U[k][j]/U[j][j];
      }
    }
  }

  for(i=0; i < N; ++i){
    for(j=0; j < N; ++j){
      printf("%f ", L[i][j]); // Lの出力
    }
    printf("\t");
    for(j=0; j < N; ++j){
      printf("%f ", U[i][j]); // Uの出力
    }
    printf("\n");
  }
  printf("\n");

  for(i=0; i < N; ++i){
    for(j=0; j < N; ++j){
      s=0;
      for(k=0; k < N; ++k){
	s+=L[i][k]*U[k][j];  // LUの出力
      }
      printf("%f ",s);
    }
    printf("\n");
  }



}

