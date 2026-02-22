import streamlit as st

st.title("الرجالة النص كوم")

name = st.text_input("Enter your name :")
name = name.lower().strip()

if name == "omar saad":
    st.write("هتسقط")
    st.balloons()

elif name == "ayman":
    st.write("هتتجوز قريب")
    st.balloons()

elif name == "saad":
    st.write("تجارة انجلش")
    st.balloons()

elif name == "ali":
    st.write("رئيس واستاذ في العجن ونفسه يشوف البابا ويقوله")
    st.balloons()

elif name == "omar fawzy":
    st.write("هكون ممنونة جدا لك لو هكرتلي اكونته")
    st.balloons()

elif name != "":
    st.write("User Not Found")
