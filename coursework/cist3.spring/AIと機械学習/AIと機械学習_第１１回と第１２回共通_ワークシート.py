# %%
import time  # このモジュールでは、時刻に関するさまざまな関数を提供します。
import random  # このモジュールでは様々な分布をもつ擬似乱数生成器を実装しています。
import matplotlib.pyplot as plt  # 可視化に関するライブラリです。
import seaborn as sn  # 可視化に関するライブラリです。
import pandas as pd
import tqdm


# %%
# 機械学習ライブラリ
from sklearn.metrics import confusion_matrix
import torch
import torch.nn as nn
import torch.nn.functional as F
import torchvision
import torchvision.transforms as transforms
from torchsummary import summary


# %%
NUM_CLASS = 10            # 分類数
IMAGE_SIZE = (32, 32, 3)  # 画像のサイズ
BATCH_SIZE = 2000         # バッチサイズ（同時に学習するデータ数）
EPOCHS = 20               # エポック（学習回数）

device = 'cuda' if torch.cuda.is_available() else 'cpu'
print(device)


# %%
transform = transforms.Compose(
    [transforms.ToTensor(),
     transforms.Normalize((0.5, 0.5, 0.5), (0.5, 0.5, 0.5))
     ])

train_dataset = torchvision.datasets.CIFAR10(root='./data', train=True, download=True, transform=transform)
train_loader = torch.utils.data.DataLoader(train_dataset, batch_size=BATCH_SIZE, shuffle=True)

test_dataset = torchvision.datasets.CIFAR10(root='./data', train=False, download=True, transform=transform)
test_loader = torch.utils.data.DataLoader(test_dataset, batch_size=BATCH_SIZE, )


classes = ('plane', 'car', 'bird', 'cat',
           'deer', 'dog', 'frog', 'horse', 'ship', 'truck')


# %%
# 画像の例を表示
pos = 1
index = random.randint(0, test_dataset.data.shape[0] / 2)
i = index

plt.figure(figsize=(16, 5))

for img in test_dataset.data[index:index + 30]:
    plt.subplot(3, 10, pos)
    plt.imshow(img)
    plt.axis('off')
    plt.title(classes[test_dataset.targets[i]])
    pos += 1
    i += 1

plt.show()

input_shape = IMAGE_SIZE[0] * IMAGE_SIZE[1] * IMAGE_SIZE[2]
output_shape = NUM_CLASS


# %%
input_shape = IMAGE_SIZE[0] * IMAGE_SIZE[1] * IMAGE_SIZE[2] # 32 * 32 * 3 = 3072
output_shape = NUM_CLASS


class Model(nn.Module):
    def __init__(self):
        super(Model, self).__init__()
        self.fc = nn.Sequential(
            nn.Linear(input_shape, 1024),
            nn.ReLU(),
            nn.Linear(1024, 1024),
            nn.ReLU(),
            nn.Linear(1024, 512),
            nn.ReLU(),
            nn.Linear(512, 512),
            nn.ReLU(),
            nn.Linear(512, output_shape),
        )
        self.softmax = nn.Softmax(dim=1)

    def forward(self, x):
        x = self.fc(x)
        x = self.softmax(x)
        return x


model = Model()
print(model)

model.to(device)
criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters())

summary(model, (input_shape,))

print('入力のサイズ：', input_shape)
print('出力のサイズ：', output_shape)


# %%

def calc_loss_and_accuracy(loader_list):
    acc = 0
    cnt = 0
    loss = 0
    for (x, y) in tqdm.tqdm(loader_list, "evaluating... ", position=0, leave=True):
        x = torch.reshape(x, (-1, 3 * 32 * 32))
        x = x.to(device)
        y = y.to(device)
        pred = model(x)
        loss += criterion(pred, y).item()
        pred = torch.argmax(pred, dim=1)
        for o, t in zip(pred, y):
            if o == t:
                acc += 1
            cnt += 1
    return loss / len(loader_list), acc / cnt


# %%
def train(epochs):
    train_losses, train_accs, test_losses, test_accs = [], [], [], []
    train_loader_list = list(train_loader)
    test_loader_list = list(test_loader)
    for epoch in range(epochs):
        for (x, y) in tqdm.tqdm(train_loader_list, f"[{epoch + 1}/{epochs}] training... ", position=0, leave=True):
            x = torch.reshape(x, (-1, 3 * 32 * 32))
            x = x.to(device)
            y = y.to(device)
            optimizer.zero_grad()
            pred = model(x)
            loss = criterion(pred, y)
            loss.backward()
            optimizer.step()

        train_loss, train_acc = calc_loss_and_accuracy(train_loader_list)
        test_loss, test_acc = calc_loss_and_accuracy(test_loader_list)
        train_losses.append(train_loss)
        test_losses.append(test_loss)
        train_accs.append(train_acc)
        test_accs.append(test_acc)

        print(
            f'\n[*] train_Loss = {train_loss} | train_Accuracy = {train_acc} | test_Loss = {test_loss}| test_Accuracy = {test_acc}')
    return train_losses, train_accs, test_losses, test_accs


st = time.time()
train_losses, train_acc, test_losses, test_acc = train(EPOCHS)
elapsed_time = time.time() - st


# %%
print('Train loss:', train_losses[len(train_losses) - 1])
print('Test loss:', test_losses[len(test_losses) - 1])

print('Train accuracy:', train_acc[len(train_acc) - 1])
print('Test accuracy:', test_acc[len(test_acc) - 1])

print('実行時間(秒) : ', elapsed_time)


# %%
plt.plot(train_acc)
plt.plot(test_acc)
plt.title('Model accuracy')
plt.ylabel('Accuracy')
plt.xlabel('Epoch')
plt.legend(['Train', 'Test'], loc='upper left')
plt.show()

plt.plot(train_losses)
plt.plot(test_losses)
plt.title('Model loss')
plt.ylabel('Loss')
plt.xlabel('Epoch')
plt.legend(['Train', 'Test'], loc='upper left')
plt.show()


# %%
def pred_class(loader_list):
    pred_classes = []
    for (x, _) in tqdm.tqdm(loader_list, "evaluating... ", position=0, leave=True):
        x = torch.reshape(x, (-1, 3 * 32 * 32)) # channel lastをchannel firstに変更している
        x = x.to(device)
        pred = model(x)
        pred_classes += torch.argmax(pred, dim=1).cpu().detach().numpy().tolist()

    return pred_classes


# %%
# 混合行列の表示
predict_classes = pred_class(list(test_loader))
print('true label    = ', test_dataset.targets[:100])
print('predict label = ', predict_classes[:100])
cmx_data = confusion_matrix(test_dataset.targets, predict_classes)
df_cmx = pd.DataFrame(cmx_data)
plt.figure(figsize=(12, 7))
sn.heatmap(df_cmx, annot=True, fmt='g', square=True, yticklabels=classes, xticklabels=classes)
plt.show()


# %%
print("image_data  = ", train_dataset.data[0])
print("image_shape = ", train_dataset.data[0].shape)


# %%
input_shape = IMAGE_SIZE
output_shape = NUM_CLASS


class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.relu = nn.ReLU()
        self.pool = nn.MaxPool2d(2, 2)

        self.conv1 = nn.Conv2d(3, 32, 3, padding=1)  # 入力のチャネル、出力のチャネル（＝フィルター数）、フィルタのサイズ（3 * 3）
        self.conv2 = nn.Conv2d(32, 64, 3, padding=1) #
        self.conv3 = nn.Conv2d(64, 128, 3, padding=1)

        self.fc1 = nn.Linear(2048, 256)
        self.fc2 = nn.Linear(256, 10)
        self.softmax = nn.Softmax(dim=1)

    def forward(self, x):
        x = self.pool(self.relu(self.conv1(x)))
        x = self.pool(self.relu(self.conv2(x)))
        x = self.pool(self.relu(self.conv3(x)))
        x = torch.flatten(x, 1)
        x = self.relu(self.fc1(x))

        x = self.fc2(x)
        x = self.softmax(x)
        return x


model = Net()
model.to(device)

criterion = nn.CrossEntropyLoss()
# optimizer = optim.SGD(model.parameters(), lr=0.001, momentum=0.9)
optimizer = torch.optim.Adam(model.parameters())
summary(model, (3, 32, 32))

print('入力のサイズ:', input_shape)
print('出力のサイズ:', output_shape)


# %%
def calc_loss_and_accuracy(loader_list):
    acc = 0
    cnt = 0
    loss = 0
    for (x, y) in tqdm.tqdm(loader_list, "evaluating... ", position=0, leave=True):
        x = x.to(device)
        y = y.to(device)
        x = torch.reshape(x, (-1, 3, 32, 32))
        pred = model(x)
        loss += criterion(pred, y).item()
        pred = torch.argmax(pred, dim=1)
        for o, t in zip(pred, y):
            if o == t:
                acc += 1
            cnt += 1
    return loss / len(loader_list), acc / cnt


# %%
def train(epochs):
    train_losses, train_accs, test_losses, test_accs = [], [], [], []
    train_loader_list = list(train_loader)
    test_loader_list = list(test_loader)
    for epoch in range(epochs):
        for (x, y) in tqdm.tqdm(train_loader_list, f"[{epoch + 1}/{epochs}] training... ", position=0, leave=True):
            x = torch.reshape(x, (-1, 3, 32, 32))
            x = x.to(device)
            y = y.to(device)
            optimizer.zero_grad()
            pred = model(x)
            loss = criterion(pred, y)
            loss.backward()
            optimizer.step()

        train_loss, train_acc = calc_loss_and_accuracy(train_loader_list)
        test_loss, test_acc = calc_loss_and_accuracy(test_loader_list)
        train_losses.append(train_loss)
        test_losses.append(test_loss)
        train_accs.append(train_acc)
        test_accs.append(test_acc)
        print(
            f'\n[*] train_Loss = {train_loss} | train_Accuracy = {train_acc} | test_Loss = {test_loss}| test_Accuracy = {test_acc}')
    return train_losses, train_accs, test_losses, test_accs


st = time.time()
train_losses, train_accs, test_losses, test_accs = train(EPOCHS)
elapsed_time = time.time() - st


# %%
print('Train loss:', train_losses[len(train_losses) - 1])
print('Test loss:', test_losses[len(test_losses) - 1])

print('Train accuracy:', train_accs[len(train_accs) - 1])
print('Test accuracy:', test_accs[len(test_accs) - 1])

print('実行時間(秒) : ', elapsed_time)


# %%
plt.plot(train_accs)
plt.plot(test_accs)
plt.title('Model accuracy')
plt.ylabel('Accuracy')
plt.xlabel('Epoch')
plt.legend(['Train', 'Test'], loc='upper left')
plt.show()

plt.plot(train_losses)
plt.plot(test_losses)
plt.title('Model loss')
plt.ylabel('Loss')
plt.xlabel('Epoch')
plt.legend(['Train', 'Test'], loc='upper left')
plt.show()


# %%
def pred_class(loader_list):
    pred_classes = []
    for (x, _) in tqdm.tqdm(loader_list, "evalueating... ", position=0, leave=True):
        x = torch.reshape(x, (-1, 3 , 32 , 32))
        x = x.to(device)
        pred = model(x)
        pred_classes += torch.argmax(pred, dim=1).cpu().detach().numpy().tolist()

    return pred_classes


# %%

# 混同行列の表示
predict_classes = pred_class(list(test_loader))
print('true label    = ', test_dataset.targets[:100])
print('predict label = ', predict_classes[:100])
cmx_data = confusion_matrix(test_dataset.targets, predict_classes)
df_cmx = pd.DataFrame(cmx_data)
plt.figure(figsize=(12, 7))
sn.heatmap(df_cmx, annot=True, fmt='g', square=True, yticklabels=classes, xticklabels=classes)
plt.show()
