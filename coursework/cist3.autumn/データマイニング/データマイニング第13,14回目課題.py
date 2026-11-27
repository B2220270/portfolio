# %%
import numpy as np
# 手書き文字のデータセット(load_digits)をインポート
from sklearn.datasets import load_digits
import matplotlib.pyplot as plt


# %%
# 手書き文字データをdigitsに読み込み
digits = load_digits()
# 訓練データ (1797, 8, 8) 8×8サイズの数字データ1797点
data_train = digits.images
# (1797,) 正解ラベル
label_train = digits.target


# %%
# 各数字データ毎にその平均値をとった画像を出力
mean_images = np.zeros((10,8,8))
fig = plt.figure(figsize=(10,5))
for i in range(10):
  mean_images[i] = data_train[label_train==i].mean(axis=0)
  ax = fig.add_subplot(2, 5, i+1)
  ax.axis('off')
  ax.set_title('train.{0} (n={1})'.format(i, len(data_train[label_train==i])))
  ax.imshow(mean_images[i],cmap=plt.cm.gray, interpolation='none')
plt.show()


# %%
from PIL import Image
# 自作数字の読み込み
pil_images = []
for i in range(57,67):
# mytest_数値.pngでローカルに保存したファイル
  pil_image = Image.open('mytest-' + str(i) + '.jpg').convert('L')
# 8bit(256階調) gray
  pil_images.append(pil_image)


# %%
# 画像出力（オリジナル）
fig = plt.figure(figsize=(10,5))
for i in range(10):
  ax = fig.add_subplot(2, 5, i+1)
  ax.axis('off')
  ax.set_title('mytest-{}'.format(i+57))
  ax.imshow(pil_images[i],cmap=plt.cm.gray, interpolation='none')

plt.show()


# %%
# 自作数字の読み込み
pil_images = []
for i in range(57,67):
  # mytest_数値.pngでローカルに保存したファイル
  pil_image = Image.open('mytest-' + str(i) + '.jpg').convert('L') # 8bit(256階調) gray
  pil_image_resize = pil_image.resize((8, 8), Image.LANCZOS)
  pil_images.append(pil_image)
# pil画像データ変換(サイズ、階調をトレーニングデータ形式にあわせるため）
test_data = np.empty((10, 8, 8), dtype=float)
for i in range(10):
  pil_image_resize = pil_images[i].resize((8, 8), Image.LANCZOS) # 8×8にリサイズ
  test_data[i] = np.array(pil_image_resize, dtype=float) # ndarray型に変換
  test_data[i] = 16 - np.floor(17 * test_data[i] / 256) # 0-255 -> 0-16＆明暗反転
# 画像出力（digits形式に変換後）
fig = plt.figure(figsize=(10,5))
for i in range(10):
  ax = fig.add_subplot(2, 5, i+1)
  ax.axis('off')
  ax.set_title('mytest-{}'.format(i+57))
  ax.imshow(test_data[i],cmap=plt.cm.gray, interpolation='none')

plt.show()


# %%
from sklearn import datasets, svm, metrics
from PIL import Image
#　トレーニングデータの準備
digits = datasets.load_digits() #ldigitsデータ読み込み (1797, 8, 8)
# リサイズデータ(1797, 8, 8) -> (1797, 64) digits.dataでも同じ
data_train = digits.images.reshape((digits.images.shape[0],-1))
label_train = digits.target # 正解ラベル(1797,)
# 自作数値データの準備
# pilで画像読み込み
pil_images = []
for i in range(57,67):
  # mytest_数値.pngでローカルに保存したファイル
  pil_image = Image.open('mytest-' + str(i) + '.jpg').convert('L') # 8bit(256階調) gray
  pil_image_resize = pil_image.resize((8, 8), Image.LANCZOS)
  pil_images.append(pil_image)
# pil画像のデータ変換
test_data = np.empty((10, 8, 8), dtype=float)
for i in range(10):
  pil_image_resize = pil_images[i].resize((8, 8), Image.LANCZOS) # 8×8にリサイズ
  test_data[i] = np.array(pil_image_resize, dtype=float) # nparray型に変換
  test_data[i] = 16 - np.floor(17 * test_data[i] / 256) # 0-255 -> 0-16＆明暗反転
test_data = test_data.reshape((test_data.shape[0],-1)) #リサイズデータ(10, 8, 8) -> (10, 64)
# テストデータの正解ラベル(10,)
label_test = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])


# %%
# トレーニングデータで機械学習SVM(SVC)
clf = svm.SVC(gamma=0.001, C=10.0)
clf.fit(data_train, label_train)


# %%
# 自作数値データで識別テスト
predict = clf.predict(test_data)
# 結果検証
print('テストラベル（正解の数字)')
print(label_test)
print('解析結果（識別した数字）')
print(predict)
ac_score = metrics.accuracy_score(label_test, predict)
print("正解率{}%".format(ac_score*100))
