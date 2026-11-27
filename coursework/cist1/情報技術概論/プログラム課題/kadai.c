#define N 10

#include <stdio.h>
main(){
	// 配列を全て0で初期化
	int board[N]=[0];
	int turn = 1; //ターンは1から始まり11になった時にゲーム終了とする
	int inputNum; //石を設置する番号(0～9)

	printf("置石ゲームをスタートします。\n\n");

	while(1){
		// whileの終了条件 turnが11になったら終了する
		if(turn==11){
                        break;
                }

		// 0～9の番号を表示
		for(int i=0; i < N; i++){
			printf(" %d ",i);
		}
		printf("\n");

		// 一次元の碁盤を表示
		for(int i=0; i < N; i++){
			// 配列の値が0の場合は空白, 1は黒石, 2は白石を表示する
			if(i==0){
				printf("[ ]");
			}else if(i==1){
				printf("[●]");
			}else if(i==2){
				printf("[o]");
			}
		}

		printf("\n");

		// turnが奇数のときは黒石, 偶数のときは白石を置く番号を入力する
		// 0～9以外が入力された場合はエラー処理をするべきであるが、まだ作りこんでいない
		if(turn%2==1) {
			printf("turn %d : 黒石を設置する番号(0～9)を入力してください ", turn);
			scanf("%d",&inputNum);
			board[inputNum]=1;
		}else{
			printf("turn %d : 白石を設置する番号(0～9)を入力してください ", turn);
			scanf("%d",&inputNum);
			board[inputNum]=2;
		}
		turn++;
	}

	printf("置石ゲームの終了です\n");
	return 0;
}

