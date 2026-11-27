package com.example.linebot.replier;

import com.linecorp.bot.model.message.Message;
import com.linecorp.bot.model.message.TextMessage;

public class Answer implements Replier{
    private QuizList quizList;

    public Answer(QuizList quizList){
        this.quizList = quizList;
    }



    @Override
    public Message reply(){
        //問題の送信
        Quiz quiz = quizList.RandomQuiz();
        return new TextMessage(
                "問題：" + quiz.getQuestion() + "\n" +
                "選択肢" + "\n" +
                "1:" + quiz.getWrongAnswer1() + "\n" +
                "2:" + quiz.getWrongAnswer2() + "\n" +
                "3:" + quiz.getWrongAnswer3() + "\n" +
                "4:" + quiz.getAnswer());
    }

    public Message ReplyAnswer(String text){
        //クイズの正誤判定
        if(text.equals("4")){
            return new TextMessage("正解です！");
        }else{
            return new TextMessage("不正解です。\n正解は4です");
        }
    }
}
