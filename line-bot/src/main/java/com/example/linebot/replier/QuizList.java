package com.example.linebot.replier;

import java.util.ArrayList;
import java.util.List;
import java.util.Random;

public class QuizList{
    private List<Quiz> quizzes;
    private Random random;

    public QuizList(){
        //クイズデータの初期化
        quizzes = new ArrayList<>();

        //クイズを用意
        quizzes.add(new Quiz("日本の首都は？","東京","大阪","京都","福岡"));
        quizzes.add(new Quiz("世界で一番高い山は？","エベレスト","キリマンジャロ","アコンカグア","デナリ"));
        quizzes.add(new Quiz("日本の最北の都市はどこ？","稚内","札幌","旭川","函館"));
        quizzes.add(new Quiz("月の表面に最初に到達した人は？","ニール・アームストロング","バズ・オルドリン","ユージン・サーナン","アラン・ビーン"));
        quizzes.add(new Quiz("ハリーポッターシリーズの作者は？","J.K.ローリング","J.R.R.トールキン","C.S.ルイス","ロアルド・ダール"));
        quizzes.add(new Quiz("元素番号１の元素は？","水素","酸素","窒素","ヘリウム"));
        quizzes.add(new Quiz("太陽系で最も大きな惑星は？","木星","土星","火星","金星"));

        this.random = new Random();
    }

    public Quiz RandomQuiz(){
        //クイズをランダムに選択
        int number = random.nextInt(7);
        return quizzes.get(number);
    }
}
