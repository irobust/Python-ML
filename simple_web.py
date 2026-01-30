import streamlit as st
import matplotlib.pyplot as plt

animals = {
    'Cat': 35,
    'Dog': 50,
    'Bird': 20
}

fig, ax = plt.subplots()
ax.pie(x=animals.values(),
       labels=animals.keys(),
       autopct="%1.2f%%",
       explode=[0, 0.1 ,0])

fig.suptitle("Animals Report")
st.pyplot(fig)

st.write("Hello Streamlit")

st.button('Refresh')