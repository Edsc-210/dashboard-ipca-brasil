# import pandas as pd

# # Criando dados fictícios
# dados = {'preco': [10, 12, 11, 15, 14, 16, 18, 17, 19, 20]}
# df = pd.DataFrame(dados)

# # Criando a média móvel de 3 dias
# df['media_movel'] = df['preco'].rolling(window=3).mean()

# print(df)

# import matplotlib.pyplot as plt

# plt.figure(figsize=(10, 5))
# plt.plot(df['preco'], label='Preço Real', alpha=0.3) # Alpha deixa clarinho
# plt.plot(df['media_movel'], label='Tendência (Rolling)', color='red')
# plt.legend()
# plt.show()

# import pandas as pd
# import numpy as np

# # Carregar dados
# df = pd.read_csv("data/ipca.csv")

# # Converter data
# df['data'] = pd.to_datetime(df['data'])

# # Ordenar
# df = df.sort_values("data")


# def calcular_ipca_12m(df, nome_coluna="valor"):
    
#     # Garantir ordenação
#     df = df.sort_values("data").copy()
    
#     #  Transformar percentual em fator
#     df["fator"] = 1 + (df[nome_coluna] / 100)
    
#     #  Rolling multiplicativo (12 meses)
#     df["ipca_12m"] = (df["fator"].rolling(window=12).apply(np.prod, raw=True))
    
#     #  Voltar para percentual
#     df["ipca_12m"] = (df["ipca_12m"] - 1) * 100
    
#     return df

# df = calcular_ipca_12m(df)
# print(df[["data", "valor", "ipca_12m"]].tail(20))


# def calcular_media_movel(df,nome_coluna="valor", janela=6):
#     df = df.sort_values("data").copy()

#     media_6m = f"media_{janela}m"

#     df[media_6m] = df[nome_coluna].rolling(window=janela).mean()

#     return df

# print()
# df = calcular_media_movel(df)
# print(df[["data", "valor", "media_6m"]].tail(15))


# print()
# print()

# def identificar_maiores_picos(df, nome_coluna="valor", top_n=5):
    
#     df_ordenado = (df.copy().sort_values(nome_coluna, ascending=False))

#     resultado = df_ordenado[["data", nome_coluna]].head(top_n)

#     return resultado

# picos = identificar_maiores_picos(df)

# print(picos)

import pandas as pd
import matplotlib.pyplot as plt

def plot_ipca_mensal(df):

    plt.figure()
    plt.plot(df["data"], df["valor"])
    plt. title("IPCA Mensal")
    plt.tight_layout()

    plt.show()
    
