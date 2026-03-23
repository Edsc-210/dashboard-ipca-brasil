import pandas as pd
import numpy as np

# Carregar dados
df = pd.read_csv("data/ipca.csv")

# Converter data
df['data'] = pd.to_datetime(df['data'])

# Ordenar
df = df.sort_values("data")


def calcular_ipca_12m(df, nome_coluna="valor"):
    
    # Garantir ordenação
    df = df.sort_values("data").copy()
    
    #  Transformar percentual em fator
    df["fator"] = 1 + (df[nome_coluna] / 100)
    
    #  Rolling multiplicativo (12 meses)
    df["ipca_12m"] = (df["fator"].rolling(window=12).apply(np.prod, raw=True))
    
    #  Voltar para percentual
    df["ipca_12m"] = (df["ipca_12m"] - 1) * 100
    
    return df


def calcular_media_movel(df,nome_coluna="valor", janela=6):
    df = df.sort_values("data").copy()

    media_6m = f"media_{janela}m"

    df[media_6m] = df[nome_coluna].rolling(window=janela).mean()

    return df



def identificar_maiores_picos(df, nome_coluna="valor", top_n=5):
    
    df_ordenado = (df.copy().sort_values(nome_coluna, ascending=False))

    resultado = df_ordenado[["data", nome_coluna]].head(top_n)

    return resultado


def identificar_maiores_12m(df, top_n=5):

    df_calculado = calcular_ipca_12m(df)

    picos_12m = identificar_maiores_picos(df_calculado, nome_coluna="ipca_12m", top_n=top_n)

    return picos_12m


def filtrar_periodo(df, data_inicio, data_fim):
    
    df_filtrado = df.copy()

    df_filtrado = df_filtrado[(df_filtrado["data"] >= data_inicio) &(df_filtrado["data"] <= data_fim)]

    return df_filtrado
