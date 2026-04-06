import streamlit as st
import pandas as pd

from src.processing import (
    calcular_media_movel,
    calcular_ipca_12m,
    filtrar_periodo
)

from src.visualization import plot_ipca_completo

# =========================
# CONFIG
# =========================
st.set_page_config(page_title="Dashboard IPCA", layout="wide")

st.title("📊 Dashboard de Inflação - Brasil (IPCA)")

# =========================
# CARREGAR DADOS
# =========================
df = pd.read_csv("data/ipca.csv")
df["data"] = pd.to_datetime(df["data"])

# =========================
# FILTROS
# =========================
st.sidebar.header("Filtros")

data_min = df["data"].min().date()
data_max = df["data"].max().date()

datas = st.sidebar.date_input(
    "Selecione o período",
    value=(data_min, data_max),
    min_value=data_min,
    max_value=data_max
)

if len(datas) == 2:
    data_inicio, data_fim = datas

    data_inicio = pd.to_datetime(data_inicio)
    data_fim = pd.to_datetime(data_fim)

    df = filtrar_periodo(df, data_inicio, data_fim)
else:
    st.warning("Selecione um intervalo válido")
    st.stop()

# =========================
# OPÇÕES DO GRÁFICO
# =========================
st.sidebar.markdown("### Opções do gráfico")

mostrar_6m = st.sidebar.checkbox("Média 6 meses", True)
mostrar_12m = st.sidebar.checkbox("Média 12 meses", True)

# =========================
# PROCESSAMENTO
# =========================
df = calcular_media_movel(df, janela=6)
df = calcular_media_movel(df, janela=12)
df = calcular_ipca_12m(df)

# =========================
# MÉTRICAS
# =========================
col1, col2 = st.columns(2)

col1.metric("Último IPCA (%)", round(df["valor"].iloc[-1], 2))
col2.metric("IPCA 12 meses (%)", round(df["ipca_12m"].iloc[-1], 2))

# =========================
# GRÁFICO
# =========================
st.subheader("📈 Gráfico")

fig = plot_ipca_completo(df, mostrar_6m, mostrar_12m)
st.pyplot(fig)

# =========================
# TABELA
# =========================
st.subheader("📋 Dados filtrados")

# 🔥 formatação melhor da data
df["data"] = df["data"].dt.strftime("%Y-%m")

st.dataframe(df.tail(10))