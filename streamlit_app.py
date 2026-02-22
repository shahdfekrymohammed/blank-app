import streamlit as st

st.title(" مصلى السيدات ")
name = st.text_input(" Enter your name :")
name = name.lower().strip()

if name == "malak mahmoud":
    st.write("بحبك يا ملوكة لوكا لوكا ❤️")
    st.balloons()

elif name == "malak reda":
    st.write("يارب تتجوزي يور هاسبيند ")
    st.balloons()

elif name == "hanaa":
    st.write("بحبك يا عناء ")
    st.balloons()

elif name == "bery":
    st.write("بحبك يا راس بيري ")
    st.balloons()

elif name == "lamia":
    st.write("بحبك يا لوز ")
    st.balloons()

elif name != "": # لو الاسم مش أي واحدة من اللي فوق ومش فاضي
    st.write("بحبك يا نووووور ❤️")
