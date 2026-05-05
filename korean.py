import streamlit as st
import random

# 単語データ（本来はCSVなどから読み込むと良い）
words = [
    {"jp": "ありがとう", "kr": "감사합니다 (カムサハムニダ)"},
    {"jp": "美味しい", "kr": "맛있어요 (マシッソヨ)"},
    {"jp": "愛してる", "kr": "사랑해요 (サランヘヨ)"}
]

st.title("🇰🇷 韓国語単語フラッシュカード")

if "current_word" not in st.session_state:
    st.session_state.current_word = random.choice(words)

st.subheader("日本語:")
st.write(f"### {st.session_state.current_word['jp']}")

if st.button("答えを表示"):
    st.success(f"韓国語: {st.session_state.current_word['kr']}")

if st.button("次の単語へ"):
    st.session_state.current_word = random.choice(words)
    st.rerun()