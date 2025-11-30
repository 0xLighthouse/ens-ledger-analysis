#!/usr/bin/env python3
"""Verify top recipients calculation and write a report under report/."""

from pathlib import Path

from analysis.data_loading import load_ledger
from analysis.reporting import save_report


REPORT_PATH = Path("report/recipients_report.md")


def verify_top_recipients(write_report: bool = True) -> None:
    """Verify the top recipients calculation with detailed breakdown."""
    df = load_ledger()
    filtered_df = df[~df["To"].isin(["DAO Wallet", "Airdrop"])]

    print("=" * 100)
    print("TOP RECIPIENTS VERIFICATION")
    print("=" * 100)
    print(f"\nTotal transactions analyzed: {len(filtered_df):,}")
    print(f"Unique recipients: {filtered_df['To'].nunique()}\n")

    recipient_totals = filtered_df.groupby("To")["Value"].sum().sort_values(ascending=False).head(15)

    print(f"{'Rank':<6} {'Recipient':<40} {'Total USD Value':<20}")
    print("-" * 100)
    for rank, (recipient, total_value) in enumerate(recipient_totals.items(), 1):
        print(f"{rank:<6} {recipient:<40} ${total_value:>18,.2f}")

    lines = [
        "# Recipient Verification",
        "",
        f"Transactions analyzed: {len(filtered_df):,}",
        f"Unique recipients: {filtered_df['To'].nunique()}",
        "",
        "Rank | Recipient | Total USD Value",
        "--- | --- | ---:",
    ]
    for rank, (recipient, total_value) in enumerate(recipient_totals.items(), 1):
        lines.append(f"{rank} | {recipient} | ${total_value:,.2f}")

    print("\n" + "=" * 100)
    print("DETAILED BREAKDOWN FOR TOP 5 RECIPIENTS")
    print("=" * 100)

    for rank, recipient in enumerate(recipient_totals.head(5).index, 1):
        recipient_data = filtered_df[filtered_df["To"] == recipient]
        lines.extend(["", f"## {recipient}", "", "Asset | # Txns | Total Amount | Total USD Value", "--- | ---: | ---: | ---:"])

        asset_breakdown = recipient_data.groupby("Asset").agg(
            {"Amount": "sum", "Value": "sum", "Transaction Hash": "count"}
        ).round(2)
        print(f"\n{rank}. {recipient}")
        print(f"   Total Transactions: {len(recipient_data)}")
        print(f"   Total USD Value: ${recipient_data['Value'].sum():,.2f}")
        for asset, row in asset_breakdown.iterrows():
            txn_count = int(row["Transaction Hash"])
            amount = row["Amount"]
            value = row["Value"]
            print(f"   {asset:<10} {txn_count:<10} {amount:>24,.2f} ${value:>18,.2f}")
            lines.append(f"{asset} | {txn_count} | {amount:,.2f} | ${value:,.2f}")

        category_breakdown = recipient_data.groupby("Category").agg(
            {"Value": "sum", "Transaction Hash": "count"}
        ).sort_values("Value", ascending=False).round(2)
        lines.extend(["", "Category | # Txns | Total USD Value", "--- | ---: | ---:"])
        for category, row in category_breakdown.iterrows():
            txn_count = int(row["Transaction Hash"])
            value = row["Value"]
            print(f"   {category:<30} {txn_count:<10} ${value:>18,.2f}")
            lines.append(f"{category} | {txn_count} | ${value:,.2f}")

    if write_report:
        save_report("\n".join(lines), REPORT_PATH)
        print(f"\nSaved recipient report to {REPORT_PATH}\n")


if __name__ == "__main__":
    verify_top_recipients()
