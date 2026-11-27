# %%
from sklearn.datasets import load_iris

# Iris データセットの読み込み(x=data, t=targetで戻ってくる）
x, t = load_iris(return_X_y=True)

# Pytorchの型のデータへの変換
import torch
import torch.nn as nn
import torch.nn.functional as F

x = torch.tensor(x, dtype=torch.float32)
t = torch.tensor(t, dtype=torch.int64)

# Pytorchでは、説明変数x、目的変数 tを一つのデータセット列にする
dataset = torch.utils.data.TensorDataset(x, t)


# %%
from torch.utils.data import DataLoader

# trainデータセット、valデータセット、testデータセットに格納するデータの数を計算する
n_train = int(len(dataset) * 0.6)
n_val = int(len(dataset) * 0.2)
n_test = len(dataset) - n_train - n_val

# 乱数を固定する
# colabが時間切れになり再実行しても同じ結果を得られるようにする
torch.manual_seed(0)

# 元のデータセットからそれぞれに分割する
train, val, test = torch.utils.data.random_split(dataset, [n_train, n_val, n_test])

# datasetの大きさを表示する
print(f'datasetの個数: {len(dataset)}')


# %%
# バッチサイズ(1回の学習で使用するデータ数)
batch_size = 25 #

train_loader = torch.utils.data.DataLoader(train, batch_size, shuffle=True)
val_loader = torch.utils.data.DataLoader(val, batch_size)
test_loader = torch.utils.data.DataLoader(test, batch_size)


# %%
from torch import nn
import torch.nn.functional as F

class NeuralNetwork(nn.Module):
  def __init__(self):
    super(NeuralNetwork, self).__init__()
    self.fc1 = nn.Linear(4,4) # 書き換えてから実行してください。そのままではエラーがでます。
    self.fc2 = nn.Linear(4,3) # 書き換えてから実行してください。そのままではエラーが出ます。

  def forward(self, x):
    x = self.fc1(x) # 入力層
    #x = F.sigmoid(x) # 活性化関数
    x = F.relu(x)
    x = self.fc2(x) # 出力層
    return x


# %%
net = NeuralNetwork() # クラスのインスタンス化
criterion = F.cross_entropy # 正解との誤差を計算する誤差関数
optimizer = torch.optim.SGD(net.parameters(), lr=0.001) # 最適化関数(確率的勾配降下法)


# %%
def calc_acc(data_loader):
  with torch.no_grad():
    accs = []
    for batch in data_loader:
      x, t = batch # data_loader内の一個のデータが入る
      y = net(x) # ニューラルネットワーククラスでの計算結果を格納する

      y_label = torch.argmax(y, dim=1) #dim=1で行ごとの最大値に対する要素番号を取得

      acc = torch.sum(y_label == t) * 1.0 / len(t)
      accs.append(acc)

    avg_acc = torch.tensor(accs).mean()

    return avg_acc


# %%
def calc_loss(data_loader):
  with torch.no_grad():
    losses = []
    for batch in data_loader:
      x, t = batch
      y = net(x)
      loss = criterion(y, t)
      losses.append(loss.item())

    avg_loss = torch.tensor(losses).mean()

    return avg_loss


# %%
import matplotlib.pyplot as plt

max_epoch = 1000

train_loss_list = []
train_acc_list = []
val_acc_list = []
val_loss_list = []
test_acc_list = []
test_loss_list = []
size = len(test_loader.dataset)

net.train()
for epoch in range(max_epoch):
  acc_list = []
  loss_list = []
  # 学習用のデータセットのループ
  for batch in train_loader:
    x, t = batch
    optimizer.zero_grad() #勾配を初期化
    y = net(x)

    # 正解率の計算　正解率=accuracy
    y_label = torch.argmax(y, dim=1)
    acc = torch.sum(y_label == t) * 1.0 / len(t)
    acc_list.append(acc) # 正解率をリストに保存

    # 誤差の計算
    loss = criterion(y, t)
    loss_list.append(loss.item()) # 誤差をリストに保存

    loss.backward() # 誤差から勾配を計算
    optimizer.step() # 勾配から重みの更新
  train_acc_list.append(sum(acc_list) / len(acc_list))
  train_loss_list.append(sum(loss_list) / len(loss_list))

  val_acc = calc_acc(val_loader)
  val_acc_list.append(val_acc)
  val_loss = calc_loss(val_loader)
  val_loss_list.append(val_loss)

  if val_loss<0.65:
      break


# %%
# trainとvalのacccuracyのグラフを出力する

plt.plot(train_acc_list)
plt.xlabel('epoch')
plt.ylabel('train accuracy')
plt.show()

plt.plot(val_acc_list)
plt.xlabel('epoch')
plt.ylabel('val accuracy')
plt.show()


# %%
# trainとvalのlossのグラフを出力する
plt.plot(train_loss_list)
plt.xlabel('epoch')
plt.ylabel('loss')
plt.show()

plt.plot(val_loss_list)
plt.xlabel('epoch')
plt.ylabel('loss')
plt.show()
