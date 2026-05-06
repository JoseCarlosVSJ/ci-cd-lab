"""Pipeline de processamento de vendas."""

import os
import pandas as pd


def load_data(filepath: str) -> pd.DataFrame:
    """Carrega o CSV de vendas."""
    return pd.read_csv(filepath, parse_dates=["date"])


def calculate_revenue(df: pd.DataFrame) -> pd.DataFrame:
    """Adiciona coluna de receita total por linha."""
    df = df.copy()
    df["revenue"] = df["quantity"] * df["unit_price"]
    return df


def summarize(df: pd.DataFrame) -> pd.DataFrame:
    """Agrega receita total por produto."""
    summary = (
        df.groupby("product")
        .agg(
            total_quantity=("quantity", "sum"),
            total_revenue=("revenue", "sum"),
        )
        .reset_index()
        .sort_values("total_revenue", ascending=False)
    )
    return summary


def save_summary(df: pd.DataFrame, output_path: str) -> None:
    """Salva o resumo em CSV."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Resumo salvo em: {output_path}")


def run(
    input_path: str = "data/sales.csv",
    output_path: str = "output/summary.csv",
) -> pd.DataFrame:
    """Executa o pipeline completo."""
    df = load_data(input_path)
    df = calculate_revenue(df)
    summary = summarize(df)
    save_summary(summary, output_path)
    return summary


if __name__ == "__main__":
    result = run()
    print(result.to_string(index=False))
