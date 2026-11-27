# %%
# !pip install -q transformers fugashi[unidic-lite]


# %%
import pandas as pd
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline
from torch.optim import AdamW


# %%
df = pd.DataFrame(
    [
        {"text": "治験により、日常生活の中での動きが改善されたと感じます。", "label": "POSITIVE"},
        {"text": "効果も副作用も特に感じませんでした", "label": "NEUTRAL"},
        {"text": "治験薬を服用した後、体の痛みが軽減されましたが、食欲が低下しました。", "label": "NEGATIVE"},
        {"text": "患者は薬を飲むことで体調が改善しましたが、時折めまいを感じることがあります。", "label": "NEGATIVE"},
        {"text": "副作用として、吐き気がありますが、効果が感じられます。", "label": "POSITIVE"},
        {"text": "治験に参加してから、体重が増加しました。", "label": "NEGATIVE"},
        {"text": "治験の影響で、眠りが深くなり、朝起きるのが少し難しく感じます。", "label": "NEGATIVE"},
        {"text": "治験中に不快感を感じることが多いですが、症状の変化も感じます。", "label": "NEUTRAL"},
        {"text": "治験中に気分の浮き沈みがありますが、全般的に状態は良好です。", "label": "POSITIVE"},
        {"text": "日常生活での痛みが軽減されました。", "label": "POSITIVE"}
     ]
)


# %%
train_docs = df["text"].tolist()
train_labels = df["label"].tolist()


# %%
model_name = "cl-tohoku/bert-large-japanese"

id2label = {0: "NEGATIVE", 1: "NEUTRAL", 2: "POSITIVE"}
label2id = {"NEGATIVE": 0, "NEUTRAL": 1, "POSITIVE": 2}

model = AutoModelForSequenceClassification.from_pretrained(model_name, num_labels=3, id2label=id2label, label2id=label2id)
tokenizer = AutoTokenizer.from_pretrained(model_name)


# %%
encodings = tokenizer(train_docs, return_tensors='pt', padding=True, truncation=True, max_length=128)
input_ids = encodings['input_ids']
attention_mask = encodings['attention_mask']


# %%
optimizer = AdamW(model.parameters(), lr=1e-5)

labels = [label2id[label] for label in train_labels]
labels = torch.tensor(labels).unsqueeze(0)
outputs = model(input_ids, attention_mask=attention_mask, labels=labels)
loss = outputs.loss
loss.backward()
optimizer.step()


# %%
sentiment_analyzer = pipeline("sentiment-analysis", model=model, tokenizer=tokenizer)


# %%
sentiment_analyzer("治験薬の服用後、頭痛が消失しましたが、皮膚にかゆみが出現しました。")


# %%
sentiment_analyzer("治験参加後、私の症状がかなり改善しました。")


# %%
sentiment_analyzer("頻繁に起こっていた胃の不快感が減少しました。")
