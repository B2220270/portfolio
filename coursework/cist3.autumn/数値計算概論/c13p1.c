#include <math.h>
#include <stdio.h>

int main()
{
  int i,j,k;

  int ip; // 第k 行以降の処理で第k 列成分の絶対値が最大の行
  double amax; // 第k 列成分の絶対値の最大値
  double tmp; // 変数を入れ替える処理の一時的な変数
  double a[4][4]={{2,4,1,-3},{-1,-2,2,4},{4,2,-3,5},{5,-4,-3,1}};
  double b[4]={0, 10, 2, 6};
  int N=4;  // 変数の数、行列の次元

  


  for(i=0; i < N; ++i){
    for(j=0; j < N; ++j){
      printf("%f\t", a[i][j]);   // 配列a,bを行列とベクトル風に表示
    }
    printf("%f\n",b[i]);
  }

  // 前進消去
  for(k=0; k < N; ++k){
    // ピボット選択
    ip=k; // ip=k とする
    amax=fabs(a[k][k]); // amax=a[k][k] に初期化
    for(i=k+1; i < N; ++i){
      if(fabs(a[i][k])>amax){
        ip=i; // |a[i][k]|がamax より大きければip=i
        amax=fabs(a[i][k]); // amax の候補を入れ替える
      }
    }
    // 行の交換
    if( ip != k ){ // ip がk でないときのみ以下を実行
      for( j=k; j<N; ++j){
	tmp=a[k][j];
	a[k][j]=a[ip][j];
	a[ip][j]=tmp;  // a[k][j] とa[ip][j] を交換
      }
      tmp=b[k];
      b[k]=b[ip];
      b[ip]=tmp; // b[k] とb[ip] を交換
      printf("ip:%d, k:%d\n",ip,k);
    }
    
    // 第k行について第0列を規格化
    b[k]=b[k]/a[k][k];
    for(j=N-1; j >= k; --j){
      a[k][j]=a[k][j]/a[k][k]; // 第k行を対角成分a[k][k]で規格化
    }
    for(i=k+1; i < N; ++i){
      // 第i行について第k列を0にする
      b[i]=b[i]-b[k]*a[i][k];
      for(j=N-1; j >= k; --j){
	a[i][j]=a[i][j]-a[k][j]*a[i][k]; // 第i行(k<i<N)について第k列を0にする
      }
    }

    printf("k:%d\n",k);
    for(i=0; i < N; ++i){
      for(j=0; j < N; ++j){
	printf("%f ", a[i][j]);     // 行列の出力
      }
      printf("%f\n",b[i]);
    }
  }

  // 後退代入
  for(j=N-1; j > 0; --j){
    for(i=j-1; i >= 0; --i){
      b[i] = b[i] - b[j]*a[i][j]; // 第i行(0<i<N)について第j列を0にする
      a[i][j] = 0;
    }
  }

  printf("k:%d\n",k);
  for(i=0; i < N; ++i){
    for(j=0; j < N; ++j){
      printf("%f ", a[i][j]);   //行列の出力
    }
    printf("%f\n",b[i]);
  }
}

