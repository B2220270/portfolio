#include <stdio.h>   // 標準入出力のプロトタイプ宣言
#include <stdlib.h>  // 標準ライブラリのプロトタイプ宣言
#include <math.h>    // 数学関数のプロトタイプ宣言

double f(double x, double y);   //関数f(x,y)のプロトタイプ宣言
double g(double x, double y);   //関数g(x,y)のプロトタイプ宣言

#define N 10000 //

int main()
{
  int i;
  double x,y,xdum,ydum;
  double deltat;
  
  x=0.0; // xの初期値
  y=1.0; // yの初期値
  
  xdum=0.0; // xのダミー変数
  ydum=0.0; // yのダミー変数
  
  deltat=0.001;  // 時間刻み幅
  
  for( i=1; i < N; ++i){
    xdum=x+f(x,y)*deltat; // xのオイラー差分をxdumに格納
    ydum=y+g(x,y)*deltat; // yのオイラー差分をydumに格納

    x=xdum; // xdumをxに代入
    y=ydum; // ydumをyに代入

    printf("%f %f %f\n", i*deltat, x, y); // 時刻 i*deltat での x,y を出力
  }

  
}


double f(double x, double y)
{
  return(y); //f(x,y)の定義
}

double g(double x, double y)
{
  return(-x); //g(x,y)の定義
}
