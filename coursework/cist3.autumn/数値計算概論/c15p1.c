#include <stdio.h>   // 標準入出力のプロトタイプ宣言
#include <stdlib.h>  // 標準ライブラリのプロトタイプ宣言
#include <math.h>    // 数学関数のプロトタイプ宣言



double f(double t,double x, double y);   //関数f()のプロトタイプ宣言
double g(double t, double x, double y);   //関数g()のプロトタイプ宣言
void rk4(double t, double x,double y, double h); //関数rk4()のプロトタイプ宣言

#define N 5000 // Nの定義
double x,y; // 大域変数 x,yの定義
double t,deltat=0.01; // 大域変数 t,deltatの定義

int main()
{

  int i;

  x=0.5;   // xの初期値
  y=0.5;   // yの初期値
  t=0;

  printf("%f %f %f\n", t, x, y); //　初期条件の出力

  for( i=1; i < N; ++i){
    rk4(t,x,y,deltat); // ルンゲ・クッタ差分で次のx,yを求める
    t=i*deltat;        // 次のtを求める
    printf("%f %f %f\n", t, x, y); // x(t),y(t) の表示
  }

}


void rk4(double tt, double xx,double yy, double h){

  double k1x, k2x, k3x, k4x; // x 方向の差分係数
  double k1y, k2y, k3y, k4y; // y方向の差分係数
  
  k1x = f(tt,xx,yy); 
  k1y = g(tt,xx,yy);
  
  k2x = f(tt+h/2,xx+k1x*(h/2),yy+k1y*(h/2));
  k2y = g(tt+h/2,xx+k1x*(h/2),yy+k1y*(h/2));
  
  k3x = f(tt+h/2,xx+k2x*(h/2),yy+k2y*(h/2));
  k3y = g(tt+h/2,xx+k2x*(h/2),yy+k2y*(h/2));
  
  k4x = f(tt+h,xx+k3x*h,yy+k3y*h);
  k4y = g(tt+h,xx+k3x*h,yy+k3y*h);
  
  x += h*(k1x+2*(k2x+k3x)+k4x)/6; // xの増分
  y += h*(k1y+2*(k2y+k3y)+k4y)/6; // yの増分
  
}



double f(double t, double x, double y)
{
  //return(y); //f(x,y)の定義
  return(y);
}

double g(double t, double x, double y)
{
  //return(-x); //g(x,y)の定義
  return(2*(1-x*x)*y-x);
}
