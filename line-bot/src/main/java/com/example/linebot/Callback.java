package com.example.linebot;

import com.example.linebot.replier.*;
import com.linecorp.bot.model.event.FollowEvent;
import com.linecorp.bot.model.message.Message;
import com.linecorp.bot.model.message.TextMessage;
import com.linecorp.bot.spring.boot.annotation.EventMapping;
import com.linecorp.bot.spring.boot.annotation.LineMessageHandler;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import com.linecorp.bot.model.event.message.TextMessageContent;
import com.linecorp.bot.model.event.MessageEvent;

@LineMessageHandler
public class Callback {

    private static final Logger log = LoggerFactory.getLogger(Callback.class);

    @EventMapping
    public Message handleFllow(FollowEvent event){
        Follow follow = new Follow(event);
        return follow.reply();
    }

    @EventMapping
    public Message handleMessage(MessageEvent<TextMessageContent> event) {
        //ユーザからのメッセージを取得
        TextMessageContent tmc = event.getMessage();
        String text;
        try{
            text = tmc.getText();
        }catch (Exception e){
            return new TextMessage("文字を入力してください");
        }

        QuizList quizList = new QuizList();
        Answer answer = new Answer(quizList);

        switch (text) {
            case "やあ": //挨拶
                Greet greet = new Greet();
                return greet.reply();
            case "おみくじ": //おみくじ
                Omikuji omikuji = new Omikuji();
                return omikuji.reply();
            case "クイズ": //クイズ
                return answer.reply();
            case "1":
                return answer.ReplyAnswer("1");
            case "2":
                return answer.ReplyAnswer("2");
            case "3":
                return answer.ReplyAnswer("3");
            case "4":
                return answer.ReplyAnswer("4");
            default: //オウム返し
                Parrot parrot = new Parrot(event);
                return parrot.reply();
        }
    }
}
