import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pandas as pd
import src.visualization as viz

df = pd.read_csv("data/ipca.csv")

df["data"] = pd.to_datetime(df["data"])

viz.plot_ipca_completo(df)





# import pandas as pd
# import matplotlib.pyplot as plt

# # Carregar dados
#  df = pd.read_csv("data/ipca.csv")

# # Converter data
# df['data'] = pd.to_datetime(df['data'])

# # Ordenar
# df = df.sort_values("data")

# # Criar acumulado 12 meses
# df['ipca_12m'] = df['valor'].rolling(12).sum()

# # Criar média móvel 6 meses
# df['media_6m'] = df['valor'].rolling(6).mean()

# # Estatísticas básicas
# print("Estatísticas do IPCA mensal:")
# print(df['valor'].describe())

# # Gráfico 1 - IPCA mensal
# plt.figure()
# plt.plot(df['data'], df['valor'])
# plt.title("IPCA Mensal")
# plt.show()

# # Gráfico 2 - IPCA acumulado 12 meses
# plt.figure()
# plt.plot(df['data'], df['ipca_12m'])
# plt.title("IPCA Acumulado 12 Meses")
# plt.show()

# # Top 5 maiores IPCA mensal
# top5 = df.sort_values("valor", ascending=False).head(5).reset_index(drop=True)
# top5['data_br'] = top5['data'].dt.strftime('%m/%Y')

# print("\nTop 5 maiores IPCA mensais:")
# print(top5[['data_br', 'valor']])

# # Top 5 maiores IPCA acumulado 12 meses
# top5_12m = df.sort_values("ipca_12m", ascending=False).head(5).reset_index(drop=True)
# top5_12m['data_br'] = top5_12m['data'].dt.strftime('%m/%Y')

# print("\nTop 5 maiores IPCA acumulado 12 meses:")
# print(top5_12m[['data_br', 'ipca_12m']])

