"""Testes automatizados do pipeline de vendas."""

import pandas as pd
import pytest
from app.pipeline import calculate_revenue, summarize


@pytest.fixture
def sample_df() -> pd.DataFrame:
    """DataFrame de exemplo para os testes."""
    return pd.DataFrame(
        {
            "date": pd.to_datetime(["2024-01-01", "2024-01-02", "2024-01-03"]),
            "product": ["Widget A", "Widget B", "Widget A"],
            "quantity": [10, 5, 8],
            "unit_price": [25.0, 40.0, 25.0],
        }
    )


def test_calculate_revenue_adds_column(sample_df: pd.DataFrame) -> None:
    """Verifica que a coluna revenue é criada."""
    result = calculate_revenue(sample_df)
    assert "revenue" in result.columns


def test_calculate_revenue_values(sample_df: pd.DataFrame) -> None:
    """Verifica os valores de receita calculados."""
    result = calculate_revenue(sample_df)
    expected = [250.0, 200.0, 200.0]
    assert list(result["revenue"]) == expected


def test_summarize_groups_by_product(sample_df: pd.DataFrame) -> None:
    """Verifica que o resumo agrupa corretamente por produto."""
    df = calculate_revenue(sample_df)
    summary = summarize(df)
    assert set(summary["product"]) == {"Widget A", "Widget B"}


def test_summarize_total_revenue(sample_df: pd.DataFrame) -> None:
    """Verifica a receita total do Widget A."""
    df = calculate_revenue(sample_df)
    summary = summarize(df)
    mask = summary["product"] == "Widget A"
    widget_a = summary[mask]["total_revenue"].values[0]
    assert widget_a == 450.0


def test_summarize_sorted_descending(sample_df: pd.DataFrame) -> None:
    """Verifica que o resumo está ordenado por receita decrescente."""
    df = calculate_revenue(sample_df)
    summary = summarize(df)
    revenues = list(summary["total_revenue"])
    assert revenues == sorted(revenues, reverse=True)
