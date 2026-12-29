import streamlit as st
import pandas as pd
import plotly.express as px

st.title("My Analysis Dashboard")

st.write("Welcome to my first dashboard!")

data = pd.DataFrame({
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Sales": [100, 200, 150, 300, 250]
})

fig = px.bar(
    data,
    x="Month",
    y="Sales",
    title="Monthly Sales Analysis"
)

st.plotly_chart(fig, use_container_width=True)

st.dataframe(data)