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

st.title("📊 Dashboard IPCA Brasil")

# =========================
# CARREGAR DADOS
# =========================
df = pd.read_csv("data/ipca.csv")
df["data"] = pd.to_datetime(df["data"])

# =========================
# 🔥 FILTRO INTERATIVO (CORRIGIDO)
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

# 👇 GARANTE que sempre tem duas datas
if len(datas) == 2:
    data_inicio, data_fim = datas

    # 🔥 CONVERSÃO CORRETA (RESOLVE O ERRO)
    data_inicio = pd.to_datetime(data_inicio)
    data_fim = pd.to_datetime(data_fim)

    df = filtrar_periodo(df, data_inicio, data_fim)

else:
    st.warning("Selecione um intervalo de datas válido.")
    st.stop()

# =========================
# PROCESSAMENTO
# =========================
df = calcular_media_movel(df, janela=6)
df = calcular_media_movel(df, janela=12)
df = calcular_ipca_12m(df)

# =========================
# GRÁFICO
# =========================
st.subheader("📈 Gráfico")

plot_ipca_completo(df)

st.image("output/grafico_ipca.png")

# =========================
# TABELA
# =========================
st.subheader("📋 Dados filtrados")
st.dataframe(df.tail(10))