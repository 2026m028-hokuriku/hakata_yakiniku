import pandas as pd
import streamlit as st
import plotly.express as px

df = pd.read_csv("hakata_yakiniku.csv")

st.title("博多 焼肉サーチ")

price_limit = st.slider(
    "予算の上限（円）",
    min_value=1000, max_value=10000, step=500, value=6000
)

score_limit = st.slider(
    "人気スコアの下限",
    min_value=0.0, max_value=20.0, step=1.0, value=5.0
)

filtered_df = df[
    (df['price'] <= price_limit) &
    (df['pop_score'] >= score_limit)
]
st.subheader(f"条件に合うお店：{len(filtered_df)}件")
st.dataframe(filtered_df[['name', 'price', 'star', 'review_count', 'pop_score']])
fig = px.scatter(
    filtered_df,
    x='pop_score',
    y='price',
    hover_data=['name', 'star', 'review_count'],
    title='人気スコアと予算の散布図'
)
st.plotly_chart(fig)