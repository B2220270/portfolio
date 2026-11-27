# %%
#　ライブラリの読み込み
from sklearn import preprocessing
from sklearn.linear_model import LinearRegression as LR
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
import matplotlib.pyplot as plt


# %%
data = pd.read_csv('ice_data.csv')


# %%
data


# %%
X = data[['temperature', 'wind_speed', 'rainfall']]
y = data['sales_volume']


# %%
# トレーニングデータとテストデータに分割
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# モデルの作成と学習
model = LR()
model.fit(X_train, y_train)


# %%
#評価
print(model.coef_)
print(model.intercept_)


# %%
# モデルの評価
y_pred = model.predict(X_test)
mse = mean_squared_error(y_test, y_pred)
print(f'Mean Squared Error: {mse}')


# %%
# 実際の売り上げと予測売り上げの比較
plt.scatter(y_test, y_pred)
plt.xlabel('Real')
plt.ylabel('Predicted')
plt.title('Sales Volume')
plt.show()


# %%
# ライブラリのインポート
import pandas as pd
import numpy as np
import random
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import torch
import tensorflow as tf
from sklearn.preprocessing import StandardScaler

# データの読み込み
ice_data = pd.read_csv('ice_data.csv')

# 日付のデータを処理（必要に応じて）
ice_data['date'] = pd.to_datetime(ice_data['date'])

# 説明変数と目的変数を設定
X = ice_data[['temperature', 'rainfall', 'wind_speed']]
y = ice_data['sales_volume']

def fix_seed(seed):
    # random
    random.seed(seed)
    # Numpy
    np.random.seed(seed)
    # Pytorch
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)
    torch.backends.cudnn.deterministic = True
    # Tensorflow
    tf.random.set_seed(seed)

SEED = 0
fix_seed(SEED)

#標準化
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# データをトレーニングセットとテストセットに分割
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=SEED)

# モデルの構築
model = LinearRegression()

# モデルの訓練
model.fit(X_train, y_train)

# テストセットでの予測
y_pred = model.predict(X_test)

# モデルの評価
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f'Mean Squared Error: {mse}') #平均二乗誤差、小さければいいモデル
print(f'R^2 Score: {r2}')

# モデルの係数
print('Coefficients:', model.coef_)
print('Intercept:', model.intercept_)


# %%
temperature = 28.7
rainfall = 2.1
windSpeed = 0
seppen = model.intercept_


# %%
salesVolume = 3.52783978*temperature + -0.06312352*rainfall + 1.40976162*windSpeed +seppen
print(salesVolume)
