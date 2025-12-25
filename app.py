import streamlit as st

st.set_page_config(page_title="Christmas Surprise 🎄")

st.title("🎅🎄 Merry Christmas 🎄🎅")

name = st.text_input("Enter Your Name 🎁")

if st.button("Open Christmas Surprise ✨"):
    if name.strip() != "":
        st.success(f"🎄 Merry Christmas {name}! 🎅✨")
        st.write("🎁 May your life be filled with joy, peace, and happiness")
        st.write("🌟 May Santa bring success and smiles to you")
        st.write("❤️ Stay blessed and keep smiling")
        st.snow()   # ❄️ Snow animation
    else:
        st.warning("Please enter your name first 🙂")
