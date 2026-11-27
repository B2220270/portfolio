# %%
# !apt install aptitude
# !aptitude install mecab libmecab-dev mecab-ipadic-utf8 git make curl xz-utils file -y
# !pip install mecab-python3==0.7


# %%
# !curl -OL https://github.com/singletongue/WikiEntVec/releases/download/20190520/jawiki.word_vectors.200d.txt.bz2
# !bunzip2 jawiki.word_vectors.200d.txt.bz2


# %%
from gensim.models import KeyedVectors
# モデルをロードする
model = KeyedVectors.load_word2vec_format('/content/jawiki.word_vectors.200d.txt', binary=False)

weight = model.get_vector('千歳') # ①
print(weight) # ②
sim = model.most_similar(['千歳']) # ③
print(sim) # ④


# %%
import numpy as np
import MeCab

num_features = 200
tagger = MeCab.Tagger("-Owakati")

#文章のベクトル（分散表現）を求める
def get_sentence_vector(sentence):
  # mecabの分かち書きでは最後に改行(\n)が出力されてしまうため、除去
  words = tagger.parse(sentence).replace(' \n', '').split()
  # 文章ベクトルの配列を用意する（各要素を0で初期化）
  sentence_vec = np.zeros((num_features,), dtype="float32")

  # ボキャブラリに登録されているものに限定する
  # なぜ限定するか（word2vecのエラー処理、知らない単語はベクトル化できない）
  wordList = []
  for w in words:
    if w in model:
      wordList.append(w)
  for word in wordList:
    word_vec = model.get_vector(word)
    # 単語ベクトルを足していく
    sentence_vec = np.add(sentence_vec, word_vec)
  if len(wordList) > 0:
    # 足したベクトルを単語の数で割って平均を求める
    sentence_vec = np.divide(sentence_vec, len(wordList))
  return sentence_vec

get_sentence_vector("文章を分散表現に変換する方法を学ぶ")


# %%
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sn
import torch
import torch.nn as nn
import torch.optim as optim
import torch.nn.functional as F
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix


# %%
#ニュース記事の読み込み
data = pd.read_csv('newsData.csv', header=None)

print(data)


# %%
#訓練データを8割、テストデータを2割に分割する
train, test = train_test_split(data, test_size=0.2)

#ニュースの分類を0~8の数字で対応させる
newsCategory = {"dokujo-tsushin": 0, "it-life-hack": 1, "kaden-channel": 2,
                "livedoor-homme": 3, "movie-enter": 4,"peachy": 5, "smax": 6,
                "sports-watch": 7, "topic-news": 8}

#NN訓練データとテストデータの設定
x_train = []
x_test = []
y_train = []
y_test = []
for i, item in train.iterrows():
  if item[1] != 'class':
    # 文章のベクトル化（訓練データ）
    x_train.append(get_sentence_vector(item[0]))
    y_train.append(newsCategory[item[1]])
for i, item in test.iterrows():
  if item[1] != 'class':
    # 文章のベクトル化（テストデータ）
    x_test.append(get_sentence_vector(item[0]))
    y_test.append(newsCategory[item[1]])
x_train_df = pd.DataFrame(x_train)
y_train_df = pd.DataFrame(y_train)
x_test_df = pd.DataFrame(x_test)
y_test_df = pd.DataFrame(y_test)

X_train = x_train_df.to_numpy()
Y_train = y_train_df.to_numpy()
X_test = x_test_df.to_numpy()
Y_test = y_test_df.to_numpy()

print(X_train.shape,X_test)
print(Y_train.shape,Y_test.shape)


# %%
class NN(nn.Module):
  def __init__(self):
    super(NN,self).__init__()
    self.fc = nn.Sequential(
        nn.Linear(200,150),
        nn.ReLU(),
        nn.Linear(150,100),
        nn.ReLU(),
        nn.Linear(100,50),
        nn.ReLU(),
        nn.Linear(50,25),
        nn.ReLU(),
        nn.Linear(25,10),
        nn.ReLU(),
        nn.Linear(10,9)
    )
  def forward(self,x):
    x = self.fc(x)
    return x

nn_model = NN()
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(nn_model.parameters(), lr = 0.0005)
loss_avg_history = []
test_accuracy_history = []


# %%
def calc_accuracy(X, Y):
  acc = 0
  cnt = 0
  for (x, y) in zip(X, Y):
    x = torch.tensor([x], dtype=torch.float)
    y = torch.tensor([y], dtype=torch.long)
    pred = nn_model(x)
    pred = torch.argmax(pred, dim=1)
    for o, t in zip(pred, y):
      if o == t:
        acc += 1
      cnt += 1
  return acc / cnt


# %%
def train(epochs):
  print('Strat Training...')
  for epoch in range(epochs):
    loss_sum = 0
    for (x,y) in zip(X_train,Y_train):
      x = torch.tensor([x],dtype=torch.float)
      y = torch.tensor(y,dtype=torch.long)

      optimizer.zero_grad()

      pred = nn_model(x)

      loss = criterion(pred,y)

      loss_sum += loss.item()

      loss.backward()

      optimizer.step()
    loss_avg = loss_sum / len(X_train)
    test_accuracy = calc_accuracy(X_test,Y_test)
    print(f'{epoch} | train_Loss = {loss_avg} | test_Accuracy = {test_accuracy}')
    loss_avg_history.append(loss_avg)
    test_accuracy_history.append(test_accuracy)
  print('Done.')


# %%
train(20)


# %%
# %matplotlib inline
import matplotlib.pyplot as plt

plt.plot(loss_avg_history, color='blue')

plt.plot(test_accuracy_history, color='orange')

x = torch.tensor(X_test, dtype=torch.float)
predict_classes = nn_model(x).cpu().detach().numpy().argmax(-1)
cmx_data = confusion_matrix(Y_test.reshape(-1), predict_classes)
df_cmx = pd.DataFrame(cmx_data)
plt.figure(figsize = (12,7))
sn.heatmap(df_cmx, annot=True, fmt='g' ,square = True,yticklabels=newsCategory,xticklabels=newsCategory)
plt.show()
