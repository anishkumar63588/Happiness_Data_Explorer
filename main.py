import streamlit as st
import pandas as pd
import plotly.express as px

# Add a Title widget
st.title("In search for happiness")

# Add two selectboxes
option_x = st.selectbox("Select the data for X-axis",
                        ("GDP", "Happiness", "Generosity"))
option_y = st.selectbox("Select the data for Y-axis",
                        ("GDP", "Happiness", "Generosity"))

# Load the dataframe
data_df = pd.read_csv("happy.csv")