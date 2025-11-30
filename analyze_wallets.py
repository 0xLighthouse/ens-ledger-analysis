#!/usr/bin/env python3
"""Analyze spending by wallet (From field) and store the report under report/."""

from pathlib import Path

import pandas as pd

from analysis.data_loading import load_ledger
from analysis.reporting import save_report


REPORT_PATH = Path("report/wallets_report.md")


def analyze_wallets(write_report: bool = True) -> None:
    """Analyze which wallets are spending funds."""
    df = load_ledger()

    print("=" * 100)
    print("SPENDING BY WALLET (FROM FIELD) ANALYSIS")
    print("=" * 100)

    wallet_spending = (
        df.groupby("From").agg({"Value": ["sum", "count", "mean"], "Transaction Hash": "nunique"})
    ).round(2)
    wallet_spending.columns = ["Total_Value", "Transaction_Count", "Avg_Value", "Unique_Txns"]
    wallet_spending = wallet_spending.sort_values("Total_Value", ascending=False)

    print(f"\nTotal unique wallets (From): {len(wallet_spending)}\n")
    print(f"{'Wallet':<30} {'Transactions':<15} {'Total Spent':<20} {'Avg Per Txn':<20}")
    print("-" * 100)
    for wallet, row in wallet_spending.iterrows():
        print(
            f"{wallet:<30} {int(row['Transaction_Count']):<15} ${row['Total_Value']:>18,.2f} ${row['Avg_Value']:>18,.2f}"
        )

    lines = [
        "# Wallet Spending Report",
        "",
        f"Total unique wallets: {len(wallet_spending)}",
        "",
        "Wallet | Transactions | Total Spent | Avg per Txn",
        "--- | ---: | ---: | ---:",
    ]
    for wallet, row in wallet_spending.head(25).iterrows():
        lines.append(
            f"{wallet} | {int(row['Transaction_Count'])} | ${row['Total_Value']:,.2f} | ${row['Avg_Value']:,.2f}"
        )

    print("\n" + "=" * 100)
    print("\nDETAILED BREAKDOWN BY TOP 5 WALLETS")
    print("=" * 100)

    for rank, wallet in enumerate(wallet_spending.head(5).index, 1):
        wallet_data = df[df["From"] == wallet]
        print(f"\n{rank}. {wallet}")
        print(f"   Total Transactions: {len(wallet_data)}")
        print(f"   Total USD Value: ${wallet_data['Value'].sum():,.2f}")
        print(f"   Date Range: {wallet_data['Date'].min().date()} to {wallet_data['Date'].max().date()}")

        category_breakdown = (
            wallet_data.groupby("Category").agg({"Value": "sum", "Transaction Hash": "count"})
            .sort_values("Value", ascending=False)
            .head(10)
            .round(2)
        )
        lines.extend(["", f"## {wallet}", "", "Category | # Txns | Total USD Value", "--- | ---: | ---:"])
        for category, row in category_breakdown.iterrows():
            txn_count = int(row["Transaction Hash"])
            value = row["Value"]
            print(f"   {category:<30} {txn_count:<10} ${value:>18,.2f}")
            lines.append(f"{category} | {txn_count} | ${value:,.2f}")

    lines.append("\n_Report truncated to top 25 wallets for brevity._")

    if write_report:
        save_report("\n".join(lines), REPORT_PATH)
        print(f"\nSaved wallet report to {REPORT_PATH}\n")


if __name__ == "__main__":
    analyze_wallets()
