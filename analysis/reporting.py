from pathlib import Path
from typing import Iterable

import pandas as pd


def _format_table(rows: Iterable[str]) -> str:
    return "\n".join(rows)


def _currency(val: float) -> str:
    return f"${val:,.2f}"


def print_summary_stats(df: pd.DataFrame) -> None:
    """Print a concise summary of the dataset to stdout."""
    print("=" * 80)
    print("ENS DAO LEDGER ANALYSIS")
    print("=" * 80)
    print(f"\nDataset Overview:")
    print(f"  Total Transactions: {len(df):,}")
    print(f"  Date Range: {df['Date'].min().date()} to {df['Date'].max().date()}")
    print(f"  Total Value: {_currency(df['Value'].sum())}")
    print(f"\n  Unique Categories: {df['Category'].nunique()}")
    print(f"  Unique Assets: {df['Asset'].nunique()}")
    print(f"  Unique Recipients (To): {df['To'].nunique()}")

    print(f"\n{'Category':<30} {'Count':<10} {'Total Value':<20}")
    print("-" * 60)
    category_summary = (
        df.groupby("Category")
        .agg({"Value": ["count", "sum"]})
        .round(2)
        .sort_values(("Value", "sum"), ascending=False)
    )
    for category, row in category_summary.iterrows():
        print(
            f"{category:<30} {int(row[('Value', 'count')]):<10} {_currency(row[('Value', 'sum')]):>18}"
        )

    print(f"\n{'Asset':<15} {'Total Amount':<25} {'Total Value':<20}")
    print("-" * 60)
    asset_summary = df.groupby("Asset").agg({"Amount": "sum", "Value": "sum"}).round(2)
    for asset, row in asset_summary.iterrows():
        print(
            f"{asset:<15} {row['Amount']:>24,.2f} {_currency(row['Value']):>18}"
        )

    print("\n" + "=" * 80 + "\n")


def generate_ledger_report(df: pd.DataFrame) -> str:
    """Return a Markdown summary of the ledger stats."""
    lines = [
        "# ENS DAO Ledger Summary",
        "",
        f"- Total transactions: {len(df):,}",
        f"- Date range: {df['Date'].min().date()} – {df['Date'].max().date()}",
        f"- Total USD value: {_currency(df['Value'].sum())}",
        f"- Unique categories: {df['Category'].nunique()}",
        f"- Unique assets: {df['Asset'].nunique()}",
        f"- Unique recipients: {df['To'].nunique()}",
        "",
        "## Top Categories",
    ]

    category_summary = (
        df.groupby("Category")
        .agg({"Value": ["count", "sum"]})
        .round(2)
        .sort_values(("Value", "sum"), ascending=False)
    )
    lines.append("Category | Transactions | Total Value")
    lines.append("--- | ---: | ---:")
    for category, row in category_summary.iterrows():
        lines.append(
            f"{category} | {int(row[('Value', 'count')])} | {_currency(row[('Value', 'sum')])}"
        )

    lines.extend(["", "## Top Assets"])
    asset_summary = df.groupby("Asset").agg({"Amount": "sum", "Value": "sum"}).round(2)
    lines.append("Asset | Total Amount | Total Value")
    lines.append("--- | ---: | ---:")
    for asset, row in asset_summary.iterrows():
        lines.append(
            f"{asset} | {row['Amount']:,.2f} | {_currency(row['Value'])}"
        )

    return _format_table(lines)


def save_report(content: str, path: Path) -> None:
    """Write report content to disk, ensuring the directory exists."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)
