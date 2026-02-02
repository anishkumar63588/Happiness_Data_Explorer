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

columns_map = {
    "GDP": "gdp",
    "Happiness": "happiness",
    "Generosity": "generosity"
}

x_array = data_df[columns_map[option_x]]
y_array = data_df[columns_map[option_y]]

st.subheader(f"{option_x} and {option_y}")

figure1 = px.scatter(x=x_array, y=y_array,
                     labels={"x": option_x, "y": option_y})
st.plotly_chart(figure1)