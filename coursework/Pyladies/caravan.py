import streamlit as st
import pandas as pd

st.title('私のデータ分析アプリ')
st.text('これはデータ分析用のアプリです')

st.markdown('## これは項目名')
st.markdown('_ これは項目の説明です')
st.markdown('_ ぴよぴよ:heart:')

"""
1. 123
2. 456
"""

df = pd.DataFrame({
    'A列': [1, 2, 3, 4],
    'B列': [10, 20, 40, 30],
    'C列': [400, 100, 200, 300],
})

st.write(df)

st.dataframe(df.style.highlight_max(axis=0), width=500, height=200)

st.subheader("PyLadies Tokyo 参加者推移")

data = [
    [15,22,5],
    [5,15,12],
    [41,40,21],
    [19,13,0],
    [23,27,0],
    [17,21,7],
    [28,8,8],
    [6,8,13],
    [7,10,20],
    [35,20,18],
    [13,9,8],
    [21,4,32],
]

months = ['1月', '2月', '3月', '4月', '5月', '6月', '7月', '8月', '9月', '10月', '11月', '12月']
chart_data = pd.DataFrame(
    data,
    columns=['2015', '2020', '2023'],
    index=pd.CategoricalIndex(months, categories=months, ordered=True)
)

st.line_chart(chart_data)
st.area_chart(chart_data)
st.bar_chart(chart_data)

st.image('./images/maple.jpg', caption='紅葉', use_column_width=True)

name = st.text_input('名前を入力してください')
st.write('名前:', name)

agree = st.checkbox('画像を表示しますか？')
if agree:
    st.image('./images/maple.jpg', caption='紅葉', use_column_width=False)

options = st.multiselect(
    'あなたの好きな色を選んでください',
    options=['青', '黄色', '赤', 'ピンク', '金色'],
    default=['青'],
)
st.write('好きな色:', options)

history = st.slider("Python歴は?", 0, 33, 3)
st.write("私のPython歴は ", history, "年です")

picture = st.camera_input("撮影!")
if picture:
    st.image(picture)

uploaded_file = st.file_uploader('画像を選択してください', type=['jpg','png'])
if uploaded_file is not None:
    st.image(uploaded_file)

uploaded_csv_file = st.file_uploader('csvファイルを選択してください', type=['csv'])
if uploaded_csv_file is not None:
    csv_df = pd.read_csv(uploaded_csv_file)
    st.write(df)

st.sidebar.markdown('[google](https://google.com)')

st.balloons()
