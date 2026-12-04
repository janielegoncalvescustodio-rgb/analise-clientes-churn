"""Baixa e carrega a base pública IBM Telco Customer Churn."""

from pathlib import Path
from urllib.request import urlopen

import pandas as pd


DATA_URL = (
    "https://raw.githubusercontent.com/IBM/"
    "telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv"
)
DATA_PATH = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "raw"
    / "telco_customer_churn.csv"
)


def main() -> None:
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)

    if not DATA_PATH.exists():
        print("Baixando a base pública da IBM...")
        with urlopen(DATA_URL, timeout=30) as response:
            DATA_PATH.write_bytes(response.read())

    df = pd.read_csv(DATA_PATH)

    print(f"Arquivo: {DATA_PATH}")
    print(f"Linhas: {df.shape[0]:,} | Colunas: {df.shape[1]}")
    print("\nColunas:")
    print(df.columns.tolist())
    print("\nTipos:")
    print(df.dtypes.to_string())


if __name__ == "__main__":
    main()
