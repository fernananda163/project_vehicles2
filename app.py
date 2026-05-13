import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Dashboard de vehículos", layout="wide")

car_data = pd.read_csv('vehicles_us.csv')

st.title("🚗 Dashboard de Análisis de Vehículos")
st.write("Explora los datos de vehículos de forma interactiva")

st.sidebar.header("⚙️ Opciones")

mostrar_hist = st.sidebar.checkbox("Mostrar histograma")
mostrar_scatter = st.sidebar.checkbox("Mostrar scatter plot")

st.divider()

col1, col2 = st.columns(2)

with col1:
    if mostrar_hist:
        st.subheader("Histograma de MPG")
        fig = px.histogram(car_data, x='mpg')
        st.plotly_chart(fig, use_container_width=True)

with col2:
    if mostrar_scatter:
        st.subheader("Peso vs MPG")
        fig = px.scatter(car_data, x='weight', y='mpg')
        st.plotly_chart(fig, use_container_width=True)