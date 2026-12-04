"""Compara clientes que cancelaram com os que permaneceram."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "raw" / "telco_customer_churn.csv"
TABLE_DIR = ROOT / "reports" / "tabelas"
FIGURE_DIR = ROOT / "reports" / "figuras"

NUMERIC_COLUMNS = ["tenure", "MonthlyCharges", "TotalCharges"]
CATEGORICAL_COLUMNS = [
    "Contract",
    "InternetService",
    "PaymentMethod",
    "TechSupport",
    "OnlineSecurity",
]


def main() -> None:
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Base não encontrada em {DATA_PATH}. "
            "Execute primeiro: python src/01_carregar_dados.py"
        )

    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA_PATH)

    # Padroniza TotalCharges e cria 0/1 para calcular taxas descritivas.
    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"].astype("string").str.strip(), errors="coerce"
    )
    df["churn_binario"] = df["Churn"].map({"Yes": 1, "No": 0})

    numeric_columns = [col for col in NUMERIC_COLUMNS if col in df.columns]
    numeric_comparison = df.groupby("Churn")[numeric_columns].agg(
        ["count", "mean", "median"]
    ).round(2)
    numeric_comparison.columns = [f"{metric}_{stat}" for metric, stat in numeric_comparison.columns]
    numeric_comparison.to_csv(
        TABLE_DIR / "comparacao_numericas_por_churn.csv", encoding="utf-8-sig"
    )

    categorical_tables = []
    for column in CATEGORICAL_COLUMNS:
        if column not in df.columns:
            continue
        table = (
            df.groupby(column, dropna=False, observed=True)
            .agg(
                clientes=("Churn", "size"),
                cancelamentos=("churn_binario", "sum"),
                taxa_churn=("churn_binario", "mean"),
            )
            .reset_index()
            .rename(columns={column: "categoria"})
        )
        table.insert(0, "variavel", column)
        table["taxa_churn_pct"] = (table["taxa_churn"] * 100).round(2)
        table["taxa_churn"] = table["taxa_churn"].round(4)
        categorical_tables.append(table)

    categorical_comparison = pd.concat(categorical_tables, ignore_index=True)
    categorical_comparison.to_csv(
        TABLE_DIR / "taxa_churn_por_categoria.csv",
        index=False,
        encoding="utf-8-sig",
    )

    # Painel com distribuições numéricas por situação e taxas por categoria.
    fig, axes = plt.subplots(4, 2, figsize=(14, 19))
    axes = axes.flatten()
    for index, column in enumerate(numeric_columns):
        ax = axes[index]
        groups = [df.loc[df["Churn"] == status, column].dropna() for status in ["No", "Yes"]]
        ax.boxplot(groups, tick_labels=["Permaneceu", "Cancelou"], showfliers=False)
        ax.set_title(f"Distribuição de {column}")
        ax.set_ylabel(column)
        ax.grid(axis="y", alpha=0.25)

    for offset, column in enumerate(CATEGORICAL_COLUMNS, start=len(numeric_columns)):
        ax = axes[offset]
        table = categorical_comparison[categorical_comparison["variavel"] == column]
        labels = table["categoria"].astype(str)
        ax.bar(labels, table["taxa_churn_pct"], color="#F2A541")
        ax.set_title(f"Taxa de churn por {column}")
        ax.set_ylabel("Churn (%)")
        ax.tick_params(axis="x", labelrotation=25)
        ax.grid(axis="y", alpha=0.25)
        for tick in ax.get_xticklabels():
            tick.set_ha("right")

    fig.suptitle(
        "Comparação descritiva de clientes por situação de churn",
        fontsize=16,
        y=0.995,
    )
    fig.tight_layout(rect=[0, 0, 1, 0.98])
    figure_path = FIGURE_DIR / "comparacao_churn.png"
    fig.savefig(figure_path, dpi=160, bbox_inches="tight")
    plt.close(fig)

    print("Resumo numérico por situação (No = permaneceu; Yes = cancelou):")
    print(numeric_comparison.to_string())
    print("\nTaxas por categoria:")
    print(categorical_comparison[["variavel", "categoria", "clientes", "cancelamentos", "taxa_churn_pct"]].to_string(index=False))
    print(f"\nTabelas salvas em: {TABLE_DIR}")
    print(f"Gráfico salvo em: {figure_path}")


if __name__ == "__main__":
    main()
