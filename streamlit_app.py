import streamlit as st

st.title("الرجالة النص كوم ")
name = st.text_input("Enter your name :")
name = name.lower().strip()

if name == "omar saad":
    st.write("هتسقط ")

elif name == "ayman":
    st.write("هتتجوز قريب ")

elif name == "saad":
    st.write("تجارة انجلش ")

elif name == "ali":
    st.write("رئيس واستاذ في العجن ونفسه يشوف البابا ويقوله ")

elif name == "omar fawzy":
    st.write("هكون ممنونة جداً لك لو هكرتلي اكونته ")
    elif name != "":
    st.write(" User Not Found ")
