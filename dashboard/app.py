import os

import pandas as pd
import plotly.express as px
import requests
import streamlit as st

API_URL = os.environ.get("API_URL", "http://spring-backend:8080/api/media")
COLORS = {"PELICULA": "#2a78d6", "SERIE": "#eb6834"}

st.set_page_config(page_title="Media Dashboard", page_icon="🎬")

st.link_button("⬅️ Volver a Media Manager", "http://localhost:80")

st.title("Dashboard de Análisis - Colección de Medios")


@st.fragment(run_every="5s")
def mostrar_dashboard():
    response = requests.get(API_URL, timeout=5)
    df = pd.DataFrame(response.json())

    if df.empty:
        st.info("Todavía no hay medios registrados.")
        return

    st.subheader("Distribución por tipo")
    conteo = df["type"].value_counts().reset_index()
    conteo.columns = ["type", "count"]
    st.plotly_chart(px.bar(conteo, x="type", y="count", color="type", color_discrete_map=COLORS))

    st.subheader("Promedio de calificación por tipo")
    promedio = df.groupby("type", as_index=False)["rating"].mean()
    st.plotly_chart(px.bar(promedio, x="type", y="rating", color="type", color_discrete_map=COLORS, range_y=[0, 10]))

    st.subheader("Datos crudos")
    st.dataframe(df)


mostrar_dashboard()
