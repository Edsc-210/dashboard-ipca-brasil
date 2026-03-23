import requests
import pandas as pd


def get_bcb_data(codigo):
    url = (
        f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados"
        f"?formato=json&dataInicial=01/01/2000&dataFinal=31/12/2024"
    )

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        "Accept": "application/json"
    }
    

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print(f"Erro ao acessar API. Status code: {response.status_code}")
        return None

    data = response.json()

    if not data:
        print("Nenhum dado retornado.")
        return None

    df = pd.DataFrame(data)
    df['data'] = pd.to_datetime(df['data'], dayfirst=True)
    df['valor'] = df['valor'].astype(float)

    return df

if __name__ == "__main__":
    print("Baixando dados do IPCA...")
    ipca = get_bcb_data(433)

    if ipca is not None:
        ipca.to_csv("data/ipca.csv", index=False)

    print("Processo finalizado!")