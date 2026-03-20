import streamlit as st
import pandas as pd
import plotly.express as px
import folium
from streamlit_folium import st_folium

st.set_page_config(page_title="PaleoDashboard", layout="wide")

# -------------------------
# MOCK DATA (baseado em paleogeografia)
# -------------------------
data = {
    "taxon": ["Dinosauria", "Dinosauria", "Mammalia", "Trilobita", "Dinosauria", "Mammalia"],
    "period": ["Jurassic", "Cretaceous", "Cenozoic", "Paleozoic", "Jurassic", "Cenozoic"],
    "continent": ["Gondwana", "Laurasia", "Laurasia", "Gondwana", "Gondwana", "Laurasia"],
    "lat": [-30, 40, 50, -20, -10, 60],
    "lon": [120, -80, 10, 100, 130, 20]
}

df = pd.DataFrame(data)

# -------------------------
# SIDEBAR
# -------------------------
st.sidebar.title("⚙️ Filtros")

taxon_filter = st.sidebar.multiselect(
    "🧬 Táxon",
    df["taxon"].unique(),
    default=df["taxon"].unique()
)

period_filter = st.sidebar.multiselect(
    "⏳ Período Geológico",
    df["period"].unique(),
    default=df["period"].unique()
)

df_filtered = df[
    (df["taxon"].isin(taxon_filter)) &
    (df["period"].isin(period_filter))
]

# -------------------------
# HEADER
# -------------------------
st.title("🌍 PaleoDashboard")
st.markdown("Análise interativa de dados paleogeográficos inspirados no Scotese")

# -------------------------
# KPIs
# -------------------------
col1, col2, col3 = st.columns(3)

col1.metric("📊 Registros", len(df_filtered))
col2.metric("🧬 Táxons", df_filtered["taxon"].nunique())
col3.metric("🌎 Continentes", df_filtered["continent"].nunique())

st.markdown("---")

# -------------------------
# TABS
# -------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Distribuição",
    "🍕 Proporção",
    "🌍 Mapa",
    "📋 Dados"
])

# -------------------------
# TAB 1 - BAR CHART
# -------------------------
with tab1:
    st.subheader("Distribuição por Período")
    
    fig = px.bar(
        df_filtered,
        x="period",
        color="taxon",
        title="Ocorrências por Período"
    )
    st.plotly_chart(fig, use_container_width=True)

# -------------------------
# TAB 2 - PIE CHART
# -------------------------
with tab2:
    st.subheader("Proporção por Continente")
    
    pie = px.pie(
        df_filtered,
        names="continent",
        title="Distribuição por Continente"
    )
    st.plotly_chart(pie, use_container_width=True)

# -------------------------
# TAB 3 - MAPA
# -------------------------
with tab3:
    st.subheader("Mapa Paleogeográfico")

    m = folium.Map(location=[0, 0], zoom_start=2)

    for _, row in df_filtered.iterrows():
        folium.CircleMarker(
            location=[row["lat"], row["lon"]],
            radius=6,
            popup=f"{row['taxon']} - {row['period']}",
            color="blue",
            fill=True
        ).add_to(m)

    st_folium(m, width=900, height=500)

# -------------------------
# TAB 4 - DATAFRAME
# -------------------------
with tab4:
    st.subheader("Dados completos")
    st.dataframe(df_filtered, use_container_width=True)

    st.download_button(
        "📥 Baixar CSV",
        df_filtered.to_csv(index=False),
        "paleo_data.csv"
    )

# -------------------------
# INFO
# -------------------------
with st.expander("ℹ️ Sobre o projeto"):
    st.write("""
    Este dashboard explora dados paleogeográficos inspirados no Paleomap Project (Scotese),
    permitindo análise interativa de distribuição de organismos ao longo do tempo geológico.
    """)