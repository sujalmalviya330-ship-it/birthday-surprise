import streamlit as st

st.set_page_config(page_title="Birthday Surprise 🎂")

st.title("🎉 Birthday Surprise 🎉")

name = st.text_input("Enter Your Name 🎁")

if st.button("Open Surprise 💖"):
    st.success(f"Happy Birthday {name} 🎂🥳")
    st.write("May your life be full of happiness ✨")
    st.write("Keep smiling always 😊")
    st.balloons()