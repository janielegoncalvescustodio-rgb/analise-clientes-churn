"""Mede associações exploratórias entre características e churn."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "raw" / "telco_customer_churn.csv"
TABLE_DIR = ROOT / "reports" / "tabelas"
FIGURE_DIR = ROOT / "reports" / "figuras"
ID_COLUMN = "customerID"
TARGET_COLUMN = "Churn"


def cramers_v(crosstab: pd.DataFrame) -> float:
    """Calcula Cramér's V a partir de uma tabela de contingência."""
    values = crosstab.to_numpy(dtype=float)
    total = values.sum()
    if total == 0 or min(values.shape) < 2:
        return float("nan")
    expected = np.outer(values.sum(axis=1), values.sum(axis=0)) / total
    chi_squared = np.sum((values - expected) ** 2 / expected)
    return float(np.sqrt((chi_squared / total) / min(values.shape[0] - 1, values.shape[1] - 1)))


def main() -> None:
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Base não encontrada em {DATA_PATH}. "
            "Execute primeiro: python src/01_carregar_dados.py"
        )

    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA_PATH)
    df[TARGET_COLUMN] = df[TARGET_COLUMN].map({"No": 0, "Yes": 1})
    if "TotalCharges" in df.columns:
        df["TotalCharges"] = pd.to_numeric(
            df["TotalCharges"].astype("string").str.strip(), errors="coerce"
        )

    # Categóricas incluem SeniorCitizen (0/1); o ID é excluído.
    categorical_columns = [
        col for col in df.select_dtypes(exclude="number").columns
        if col not in {ID_COLUMN, TARGET_COLUMN}
    ]
    if "SeniorCitizen" in df.columns:
        categorical_columns.append("SeniorCitizen")

    categorical_results = []
    for column in categorical_columns:
        table = pd.crosstab(df[column], df[TARGET_COLUMN])
        rates = df.groupby(column, observed=True)[TARGET_COLUMN].agg(["count", "mean"])
        if rates.empty:
            continue
        low_category = rates["mean"].idxmin()
        high_category = rates["mean"].idxmax()
        categorical_results.append(
            {
                "variavel": column,
                "cramers_v": cramers_v(table),
                "categoria_menor_taxa": str(low_category),
                "taxa_menor_pct": rates.loc[low_category, "mean"] * 100,
                "n_menor_categoria": int(rates.loc[low_category, "count"]),
                "categoria_maior_taxa": str(high_category),
                "taxa_maior_pct": rates.loc[high_category, "mean"] * 100,
                "n_maior_categoria": int(rates.loc[high_category, "count"]),
                "amplitude_taxas_pp": (rates["mean"].max() - rates["mean"].min()) * 100,
            }
        )

    categorical_summary = pd.DataFrame(categorical_results).sort_values(
        "cramers_v", ascending=False
    )
    categorical_summary.to_csv(
        TABLE_DIR / "associacoes_categoricas.csv", index=False, encoding="utf-8-sig"
    )

    numeric_columns = [
        col for col in ["tenure", "MonthlyCharges", "TotalCharges"]
        if col in df.columns
    ]
    numeric_results = []
    for column in numeric_columns:
        paired = df[[column, TARGET_COLUMN]].dropna()
        numeric_results.append(
            {
                "variavel": column,
                "n": len(paired),
                "correlacao_pearson_com_churn": paired[column].corr(paired[TARGET_COLUMN]),
                "mediana_permaneceu": paired.loc[paired[TARGET_COLUMN] == 0, column].median(),
                "mediana_cancelou": paired.loc[paired[TARGET_COLUMN] == 1, column].median(),
            }
        )

    numeric_summary = pd.DataFrame(numeric_results)
    numeric_summary.to_csv(
        TABLE_DIR / "associacoes_numericas.csv", index=False, encoding="utf-8-sig"
    )

    fig, axes = plt.subplots(1, 2, figsize=(14, 7))
    cat_plot = categorical_summary.sort_values("cramers_v")
    axes[0].barh(cat_plot["variavel"], cat_plot["cramers_v"], color="#4C78A8")
    axes[0].set_title("Associação categórica com churn (Cramér's V)")
    axes[0].set_xlabel("Cramér's V")
    axes[0].grid(axis="x", alpha=0.25)

    num_plot = numeric_summary.assign(
        abs_correlacao=numeric_summary["correlacao_pearson_com_churn"].abs()
    ).sort_values("abs_correlacao")
    axes[1].barh(num_plot["variavel"], num_plot["abs_correlacao"], color="#F2A541")
    axes[1].set_title("Associação numérica com churn (|correlação|)")
    axes[1].set_xlabel("Valor absoluto da correlação de Pearson")
    axes[1].grid(axis="x", alpha=0.25)

    fig.suptitle("Força de associações exploratórias com churn", fontsize=15)
    fig.tight_layout()
    figure_path = FIGURE_DIR / "forca_associacoes.png"
    fig.savefig(figure_path, dpi=160, bbox_inches="tight")
    plt.close(fig)

    print("Associações categóricas (Cramér's V, em ordem decrescente):")
    print(categorical_summary.round(3).to_string(index=False))
    print("\nAssociações numéricas (correlação de Pearson com churn 0/1):")
    print(numeric_summary.round(3).to_string(index=False))
    print("\nInterpretação: medidas exploratórias não ajustadas; associação não implica causalidade.")
    print(f"Tabelas salvas em: {TABLE_DIR}")
    print(f"Gráfico salvo em: {figure_path}")


if __name__ == "__main__":
    main()
