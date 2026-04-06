import pandas as pd
import matplotlib.pyplot as plt

from src.processing import (
    calcular_media_movel,
    calcular_ipca_12m,
    identificar_maiores_picos
)

def plot_ipca_completo(df, mostrar_6m=True, mostrar_12m=True):

    # calcular indicadores usando processing
    df = calcular_media_movel(df, janela=6)
    df = calcular_media_movel(df, janela=12)
    df = calcular_ipca_12m(df)

    # estilo visual
    plt.style.use("seaborn-v0_8")

    fig, ax = plt.subplots(figsize=(14,7))

    # linha principal
    ax.plot(df["data"], df["valor"], label="IPCA mensal", alpha=0.6, linewidth=1.8)

    # médias condicionais (checkbox)
    if mostrar_6m:
        ax.plot(df["data"], df["media_6m"], label="Média 6m", linestyle="--", linewidth=2)

    if mostrar_12m:
        ax.plot(df["data"], df["media_12m"], label="Média 12m", linestyle=":", linewidth=2)

    # meta de inflação
    ax.axhline(0.25, linestyle="--", linewidth=1.5, alpha=0.7, label="Meta inflação (≈0.25% mês)")
    ax.fill_between(df["data"], 0.25, df["valor"], where=(df["valor"] > 0.25), alpha=0.08)

    # eventos econômicos
    ax.axvspan("2008-09-01", "2009-06-01", alpha=0.15, label="Crise 2008")
    ax.axvspan("2015-01-01", "2016-12-01", alpha=0.15, label="Crise Brasil")
    ax.axvspan("2020-03-01", "2022-05-01", alpha=0.15, label="Pandemia")

    # picos
    picos = identificar_maiores_picos(df, top_n=5)
    ax.scatter(picos["data"], picos["valor"], s=110, color="darkred", edgecolor="black", zorder=5, label="Maiores picos")

    # títulos
    ax.set_title("Inflação no Brasil — IPCA mensal e tendência", fontsize=16, pad=15)
    ax.set_xlabel("Ano")
    ax.set_ylabel("Variação (%)")

    # estilo
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.set_facecolor("#f7f7f7")

    ax.set_axisbelow(True)
    ax.grid(True, linestyle="--", alpha=0.3)

    ax.legend()

    ax.margins(x=0)
    plt.tight_layout()

    return fig  
import matplotlib.pyplot as plt

from src.processing import (
    calcular_media_movel,
    calcular_ipca_12m,
    identificar_maiores_picos
)

def plot_ipca_completo(df, mostrar_6m=True, mostrar_12m=True):

    # calcular indicadores usando processing
    df = calcular_media_movel(df, janela=6)
    df = calcular_media_movel(df, janela=12)
    df = calcular_ipca_12m(df)

    # estilo visual
    plt.style.use("seaborn-v0_8")

    fig, ax = plt.subplots(figsize=(14,7))

    # linha principal
    ax.plot(df["data"], df["valor"], label="IPCA mensal", alpha=0.6, linewidth=1.8)

    # médias condicionais (checkbox)
    if mostrar_6m:
        ax.plot(df["data"], df["media_6m"], label="Média 6m", linestyle="--", linewidth=2)

    if mostrar_12m:
        ax.plot(df["data"], df["media_12m"], label="Média 12m", linestyle=":", linewidth=2)

    # meta de inflação
    ax.axhline(0.25, linestyle="--", linewidth=1.5, alpha=0.7, label="Meta inflação (≈0.25% mês)")
    ax.fill_between(df["data"], 0.25, df["valor"], where=(df["valor"] > 0.25), alpha=0.08)

    # eventos econômicos
    ax.axvspan("2008-09-01", "2009-06-01", alpha=0.15, label="Crise 2008")
    ax.axvspan("2015-01-01", "2016-12-01", alpha=0.15, label="Crise Brasil")
    ax.axvspan("2020-03-01", "2022-05-01", alpha=0.15, label="Pandemia")

    # picos
    picos = identificar_maiores_picos(df, top_n=5)
    ax.scatter(picos["data"], picos["valor"], s=110, color="darkred", edgecolor="black", zorder=5, label="Maiores picos")

    # títulos
    ax.set_title("Inflação no Brasil — IPCA mensal e tendência", fontsize=16, pad=15)
    ax.set_xlabel("Ano")
    ax.set_ylabel("Variação (%)")

    # estilo
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.set_facecolor("#f7f7f7")

    ax.set_axisbelow(True)
    ax.grid(True, linestyle="--", alpha=0.3)

    ax.legend()

    ax.margins(x=0)
    plt.tight_layout()

    return fig  # 🔥 ESSENCIAL PRO STREAMLIT