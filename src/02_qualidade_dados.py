"""Audita a qualidade e resume as distribuições da base de churn."""

from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "raw" / "telco_customer_churn.csv"
OUTPUT_DIR = ROOT / "reports" / "tabelas"
ID_COLUMN = "customerID"
TARGET_COLUMN = "Churn"


def main() -> None:
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Base não encontrada em {DATA_PATH}. "
            "Execute primeiro: python src/01_carregar_dados.py"
        )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA_PATH)

    # TotalCharges pode conter espaços em branco; convertê-los explicita esses casos como ausentes.
    if "TotalCharges" in df.columns:
        total_charges = df["TotalCharges"].astype("string").str.strip()
        df["TotalCharges"] = pd.to_numeric(total_charges, errors="coerce")

    quality = pd.DataFrame(
        {
            "tipo": df.dtypes.astype(str),
            "ausentes": df.isna().sum(),
            "percentual_ausente": (df.isna().mean() * 100).round(2),
            "valores_distintos": df.nunique(dropna=True),
        }
    ).sort_values("ausentes", ascending=False)

    print(f"Dimensões: {df.shape[0]:,} linhas × {df.shape[1]} colunas")
    print(f"Linhas duplicadas completas: {df.duplicated().sum():,}")
    if ID_COLUMN in df.columns:
        print(f"IDs duplicados: {df[ID_COLUMN].duplicated().sum():,}")
    print("\nQualidade por coluna:")
    print(quality.to_string())
    quality.to_csv(OUTPUT_DIR / "qualidade_dados.csv", encoding="utf-8-sig")

    numeric_columns = df.select_dtypes(include="number").columns.tolist()
    numeric_summary = df[numeric_columns].describe().T.round(2)
    numeric_summary.to_csv(
        OUTPUT_DIR / "resumo_numericas.csv", encoding="utf-8-sig"
    )
    print("\nResumo das variáveis numéricas:")
    print(numeric_summary.to_string())

    # Mantém as variáveis categóricas e SeniorCitizen; exclui o identificador.
    categorical_columns = df.select_dtypes(exclude="number").columns.tolist()
    if "SeniorCitizen" in df.columns:
        categorical_columns.append("SeniorCitizen")
    categorical_columns = [
        column
        for column in categorical_columns
        if column != ID_COLUMN
    ]

    distributions = []
    for column in categorical_columns:
        counts = df[column].value_counts(dropna=False)
        percentages = df[column].value_counts(normalize=True, dropna=False) * 100
        for value, count in counts.items():
            distributions.append(
                {
                    "variavel": column,
                    "categoria": "(ausente)" if pd.isna(value) else str(value),
                    "clientes": int(count),
                    "percentual": round(float(percentages.loc[value]), 2),
                }
            )

    distribution_table = pd.DataFrame(distributions)
    distribution_table.to_csv(
        OUTPUT_DIR / "distribuicoes_categoricas.csv",
        index=False,
        encoding="utf-8-sig",
    )

    if TARGET_COLUMN in df.columns:
        churn_counts = df[TARGET_COLUMN].value_counts(dropna=False)
        churn_summary = pd.DataFrame(
            {
                "clientes": churn_counts,
                "percentual": (df[TARGET_COLUMN].value_counts(normalize=True, dropna=False) * 100).round(2),
            }
        )
        churn_summary.to_csv(
            OUTPUT_DIR / "proporcao_churn.csv", encoding="utf-8-sig"
        )
        print("\nDistribuição de Churn:")
        print(churn_summary.to_string())

    print(f"\nTabelas salvas em: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
