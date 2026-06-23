import streamlit as st
import pandas as pd
import numpy as np
st.title('This is sanjana app,my sister name is Yazhini')
genre = st.radio(
    "What's your favorite movie genre",
    ["Biriyani[Comedy]", "***kuchipudi***", "silambam :movie_camera:"],
    captions=[
        "i like to eat.",
        "i like to dance.",
        "i like to play.",
    ],
)

if genre == ":rainbow[Comedy]":
    st.write("You selected comedy.")
else:
    st.write("You didn't select comedy.")