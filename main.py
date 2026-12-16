import streamlit as st
import random

st.title("Number Generator")

st.write("Generate a random number!")

if st.button("Generate Number"):
    number = random.randint(1, 10)
    st.write("Your random number is:", number)