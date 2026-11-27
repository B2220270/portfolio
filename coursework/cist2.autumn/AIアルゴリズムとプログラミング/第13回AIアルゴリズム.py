# %%
# ライブラリのインポート
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# データの設定
corpus = [
'I have a book',
'I read a notebook',
'This is a book',
]

# データの表示
print(corpus)

# TfidfVectorizer
vectorizer = TfidfVectorizer()

# TF-IDFの処理を実行
tfidf = vectorizer.fit_transform(corpus)

# 結果の表示
print(vectorizer.get_feature_names_out())
print(tfidf.toarray())

# 類似度の計算
sim = cosine_similarity(tfidf)

# 類似度の表示
print(sim)

print(sim[0][1]) # 文字列1と文字列2の類似度
print(sim[0][2]) # 文字列1と文字列3の類似度
print(sim[1][2]) # 文字列2と文字列3の類似度


# %%
# Mecabのインストール
# !apt install aptitude
# !aptitude install mecab libmecab-dev mecab-ipadic-utf8 git make curl xz-utils file -y
# !pip install mecab-python3==0.7


# %%
import MeCab

tagger = MeCab.Tagger('-Owakati')

sentence = '私は情報系の授業を受ける'
wakati = tagger.parse(sentence)
print(wakati)


# %%
#課題１
# ライブラリのインポート
import MeCab
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

tagger = MeCab.Tagger('-Owakati')

sentences = [
 '私は情報系の学生です',
 '私は情報系の授業を受ける',
 'これはAIのプログラミングの授業です',
]

corpus = []

for sentence in sentences:
  wakati = tagger.parse(sentence)
  corpus.append(wakati)

# データの表示
print(corpus)

# TfidfVectorizer
vectorizer = TfidfVectorizer(token_pattern=u'(?u)\\b\\w+\\b')

# TF-IDFの処理を実行
tfidf = vectorizer.fit_transform(corpus)

# 結果の表示
print(vectorizer.get_feature_names_out())
print(tfidf.toarray())

# 類似度の計算
sim = cosine_similarity(tfidf)

# 類似度の表示
print(sim)

print(sim[0][1]) # 文字列1と文字列2の類似度
print(sim[0][2]) # 文字列1と文字列3の類似度
print(sim[1][2]) # 文字列2と文字列3の類似度


# %%
#課題2
# ライブラリのインポート
import pandas as pd
import MeCab
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

df=pd.read_csv('cbt.csv')

tagger = MeCab.Tagger('-Owakati')

sentences = [
 df["sentence"][0],
 df["sentence"][1],
 df["sentence"][2],
 df["sentence"][3],
 df["sentence"][4]
]

corpus = []

for sentence in sentences:
  wakati = tagger.parse(sentence)
  corpus.append(wakati)

# データの表示
print(corpus)

# TfidfVectorizer
vectorizer = TfidfVectorizer(token_pattern=u'(?u)\\b\\w+\\b')

# TF-IDFの処理を実行
tfidf = vectorizer.fit_transform(corpus)

# 結果の表示
print(vectorizer.get_feature_names_out())
print(tfidf.toarray())

# 類似度の計算
sim = cosine_similarity(tfidf)

# 類似度の表示
print(sim)


for i in range(4):
  for j in range(i+1,5):
    print(str(i+1)+"と"+str(j+1)+"の類似度は")
    print(sim[i][j])
