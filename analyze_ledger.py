#!/usr/bin/env python3
"""Run the ENS DAO ledger analysis and generate plots + reports."""

from pathlib import Path

from analysis.data_loading import load_ledger
from analysis.plots import (
    plot_asset_distribution,
    plot_category_breakdown,
    plot_category_timeline,
    plot_spending_over_time,
    plot_top_recipients,
    plot_transaction_count_analysis,
    plot_wallet_flow,
    plot_wallet_diversity_metrics,
    plot_wallet_spending,
    plot_wallet_unique_projects_over_time,
)
from analysis.reporting import generate_ledger_report, print_summary_stats, save_report


PLOTS_DIR = Path("plots")
REPORTS_DIR = Path("report")
DATA_PATH = Path("data/281125-big_picture_ledger.csv")


def main() -> None:
    print("\nLoading data...")
    df = load_ledger(DATA_PATH)
    print(f"Loaded {len(df)} transactions\n")

    print_summary_stats(df)

    print("Generating visualizations...\n")
    plot_spending_over_time(df, PLOTS_DIR)
    plot_category_breakdown(df, PLOTS_DIR)
    plot_asset_distribution(df, PLOTS_DIR)
    plot_top_recipients(df, PLOTS_DIR)
    plot_wallet_spending(df, PLOTS_DIR)
    plot_wallet_flow(df, PLOTS_DIR)
    plot_wallet_unique_projects_over_time(df, PLOTS_DIR)
    plot_wallet_diversity_metrics(df, PLOTS_DIR)
    plot_category_timeline(df, PLOTS_DIR)
    plot_transaction_count_analysis(df, PLOTS_DIR)

    report_path = REPORTS_DIR / "ledger_overview.md"
    save_report(generate_ledger_report(df), report_path)
    print(f"✓ Saved report: {report_path}")

    print("\n" + "=" * 80)
    print("Analysis complete! Outputs stored in:")
    print(f"  Plots: {PLOTS_DIR.resolve()}")
    print(f"  Report: {report_path.resolve()}")
    print("=" * 80 + "\n")


if __name__ == "__main__":
    main()
