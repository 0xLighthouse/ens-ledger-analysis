from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (14, 8)
plt.rcParams["font.size"] = 10


def _out_path(filename: str, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / filename


def plot_spending_over_time(df: pd.DataFrame, output_dir: Path = Path("plots")) -> None:
    """Create a time series plot of spending."""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))

    monthly_spending = df.groupby("Month")["Value"].sum().reset_index()
    monthly_spending["Month"] = monthly_spending["Month"].astype(str)

    ax1.plot(
        monthly_spending["Month"],
        monthly_spending["Value"],
        marker="o",
        linewidth=2,
        markersize=6,
        color="#2E86AB",
    )
    ax1.fill_between(
        range(len(monthly_spending)),
        monthly_spending["Value"],
        alpha=0.3,
        color="#2E86AB",
    )
    ax1.set_title("Monthly Total Spending", fontsize=16, fontweight="bold", pad=20)
    ax1.set_xlabel("Month", fontsize=12)
    ax1.set_ylabel("Total Value (USD)", fontsize=12)
    ax1.grid(True, alpha=0.3)
    ax1.tick_params(axis="x", rotation=45)
    ax1.yaxis.set_major_formatter(
        plt.FuncFormatter(
            lambda x, p: f"${x/1e6:.1f}M" if x >= 1e6 else f"${x/1e3:.0f}K"
        )
    )

    quarterly_spending = df.groupby("Quarter")["Value"].sum().reset_index()
    quarterly_spending["Quarter"] = quarterly_spending["Quarter"].astype(str)

    bars = ax2.bar(
        quarterly_spending["Quarter"],
        quarterly_spending["Value"],
        color="#A23B72",
        alpha=0.8,
        edgecolor="black",
        linewidth=1.2,
    )
    ax2.set_title("Quarterly Total Spending", fontsize=16, fontweight="bold", pad=20)
    ax2.set_xlabel("Quarter", fontsize=12)
    ax2.set_ylabel("Total Value (USD)", fontsize=12)
    ax2.grid(True, alpha=0.3, axis="y")
    ax2.tick_params(axis="x", rotation=45)

    for bar in bars:
        height = bar.get_height()
        ax2.text(
            bar.get_x() + bar.get_width() / 2.0,
            height,
            f"${height/1e6:.2f}M" if height >= 1e6 else f"${height/1e3:.0f}K",
            ha="center",
            va="bottom",
            fontsize=9,
            fontweight="bold",
        )

    ax2.yaxis.set_major_formatter(
        plt.FuncFormatter(
            lambda x, p: f"${x/1e6:.1f}M" if x >= 1e6 else f"${x/1e3:.0f}K"
        )
    )

    plt.tight_layout()
    plt.savefig(_out_path("spending_over_time.png", output_dir), dpi=300, bbox_inches="tight")
    plt.close()


def plot_category_breakdown(df: pd.DataFrame, output_dir: Path = Path("plots")) -> None:
    """Create visualizations for spending by category."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))

    category_totals = df.groupby("Category")["Value"].sum().sort_values(ascending=False)
    colors = sns.color_palette("husl", len(category_totals))

    wedges, texts, autotexts = ax1.pie(
        category_totals.values,
        labels=category_totals.index,
        autopct="%1.1f%%",
        colors=colors,
        startangle=90,
        textprops={"fontsize": 10},
    )

    for autotext in autotexts:
        autotext.set_color("white")
        autotext.set_fontweight("bold")

    ax1.set_title("Spending Distribution by Category", fontsize=16, fontweight="bold", pad=20)

    category_totals_sorted = category_totals.sort_values()
    bars = ax2.barh(
        range(len(category_totals_sorted)),
        category_totals_sorted.values,
        color=colors[::-1],
        edgecolor="black",
        linewidth=1,
    )
    ax2.set_yticks(range(len(category_totals_sorted)))
    ax2.set_yticklabels(category_totals_sorted.index)
    ax2.set_xlabel("Total Value (USD)", fontsize=12)
    ax2.set_title("Total Spending by Category", fontsize=16, fontweight="bold", pad=20)
    ax2.grid(True, alpha=0.3, axis="x")

    for bar in bars:
        width = bar.get_width()
        ax2.text(
            width,
            bar.get_y() + bar.get_height() / 2.0,
            f" ${width/1e6:.2f}M" if width >= 1e6 else f" ${width/1e3:.0f}K",
            ha="left",
            va="center",
            fontsize=9,
            fontweight="bold",
        )

    ax2.xaxis.set_major_formatter(
        plt.FuncFormatter(
            lambda x, p: f"${x/1e6:.1f}M" if x >= 1e6 else f"${x/1e3:.0f}K"
        )
    )

    plt.tight_layout()
    plt.savefig(_out_path("category_breakdown.png", output_dir), dpi=300, bbox_inches="tight")
    plt.close()


def plot_asset_distribution(df: pd.DataFrame, output_dir: Path = Path("plots")) -> None:
    """Create visualizations for spending by asset type."""
    fig, ax = plt.subplots(figsize=(12, 8))
    asset_totals = df.groupby("Asset")["Value"].sum().sort_values(ascending=False)

    colors = ["#FF6B6B", "#4ECDC4", "#45B7D1", "#FFA07A", "#98D8C8"]
    bars = ax.bar(
        range(len(asset_totals)),
        asset_totals.values,
        color=colors[: len(asset_totals)],
        edgecolor="black",
        linewidth=1.5,
        alpha=0.8,
    )

    ax.set_xticks(range(len(asset_totals)))
    ax.set_xticklabels(asset_totals.index, fontsize=12, fontweight="bold")
    ax.set_ylabel("Total Value (USD)", fontsize=12)
    ax.set_title("Total Value by Asset Type", fontsize=16, fontweight="bold", pad=20)
    ax.grid(True, alpha=0.3, axis="y")

    for bar in bars:
        height = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2.0,
            height,
            f"${height/1e6:.2f}M" if height >= 1e6 else f"${height/1e3:.0f}K",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
        )

    ax.yaxis.set_major_formatter(
        plt.FuncFormatter(
            lambda x, p: f"${x/1e6:.1f}M" if x >= 1e6 else f"${x/1e3:.0f}K"
        )
    )

    plt.tight_layout()
    plt.savefig(_out_path("asset_distribution.png", output_dir), dpi=300, bbox_inches="tight")
    plt.close()


def plot_top_recipients(df: pd.DataFrame, output_dir: Path = Path("plots"), top_n: int = 50) -> None:
    """Plot the top recipients by total value received using log scale."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 25))

    filtered_df = df[~df["To"].isin(["DAO Wallet", "Airdrop"])]
    recipient_totals = (
        filtered_df.groupby("To")["Value"].sum().sort_values(ascending=False).head(top_n)
    )

    colors = plt.cm.viridis(np.linspace(0, 1, len(recipient_totals)))
    bars1 = ax1.barh(
        range(len(recipient_totals)),
        recipient_totals.values,
        color=colors,
        edgecolor="black",
        linewidth=0.8,
    )

    ax1.set_xscale("log")
    ax1.set_yticks(range(len(recipient_totals)))
    ax1.set_yticklabels(recipient_totals.index, fontsize=8)
    ax1.set_xlabel("Total Value Received (USD) - Log Scale", fontsize=12)
    ax1.set_title(
        f"Top {top_n} Recipients by Total Value (Log Scale)",
        fontsize=14,
        fontweight="bold",
        pad=20,
    )
    ax1.grid(True, alpha=0.3, axis="x", which="both")

    for bar in bars1:
        width = bar.get_width()
        ax1.text(
            width * 1.15,
            bar.get_y() + bar.get_height() / 2.0,
            f"${width/1e6:.2f}M" if width >= 1e6 else f"${width/1e3:.0f}K",
            ha="left",
            va="center",
            fontsize=7,
            fontweight="bold",
        )

    from matplotlib.ticker import FuncFormatter

    def log_formatter(x, p):
        if x >= 1e6:
            return f"${x/1e6:.0f}M"
        if x >= 1e3:
            return f"${x/1e3:.0f}K"
        return f"${x:.0f}"

    ax1.xaxis.set_major_formatter(FuncFormatter(log_formatter))

    tier1 = recipient_totals[recipient_totals >= 1e6]
    tier2 = recipient_totals[(recipient_totals >= 1e5) & (recipient_totals < 1e6)]
    tier3 = recipient_totals[recipient_totals < 1e5]

    y_pos = 0
    tier_colors = []
    tier_boundaries = []

    for tier_data, color_start, color_end, tier_name in [
        (tier1, "#1a535c", "#4ecdc4", ">= $1M"),
        (tier2, "#ff6b6b", "#ffa07a", "$100K-$1M"),
        (tier3, "#6c5ce7", "#a29bfe", "< $100K"),
    ]:
        if len(tier_data) > 0:
            tier_boundaries.append((y_pos, len(tier_data), tier_name))
            n_items = len(tier_data)
            gradient = np.linspace(0, 1, n_items)
            import matplotlib.colors as mcolors

            color_start_rgb = mcolors.hex2color(color_start)
            color_end_rgb = mcolors.hex2color(color_end)
            for g in gradient:
                r = color_start_rgb[0] + (color_end_rgb[0] - color_start_rgb[0]) * g
                gr = color_start_rgb[1] + (color_end_rgb[1] - color_start_rgb[1]) * g
                b = color_start_rgb[2] + (color_end_rgb[2] - color_start_rgb[2]) * g
                tier_colors.append((r, gr, b))
            y_pos += len(tier_data)

    bars2 = ax2.barh(
        range(len(recipient_totals)),
        recipient_totals.values,
        color=tier_colors,
        edgecolor="black",
        linewidth=0.8,
    )

    ax2.set_yticks(range(len(recipient_totals)))
    ax2.set_yticklabels(recipient_totals.index, fontsize=8)
    ax2.set_xlabel("Total Value Received (USD) - Linear Scale", fontsize=12)
    ax2.set_title(
        f"Top {top_n} Recipients by Value Tier", fontsize=14, fontweight="bold", pad=20
    )
    ax2.grid(True, alpha=0.3, axis="x")

    for y_start, count, tier_name in tier_boundaries:
        if y_start > 0:
            ax2.axhline(y=y_start - 0.5, color="red", linestyle="--", linewidth=2, alpha=0.7)
        y_middle = y_start + count / 2
        ax2.text(
            ax2.get_xlim()[1] * 0.02,
            y_middle,
            tier_name,
            fontsize=10,
            fontweight="bold",
            bbox=dict(boxstyle="round", facecolor="white", alpha=0.8, edgecolor="black"),
        )

    for bar in bars2:
        width = bar.get_width()
        ax2.text(
            width,
            bar.get_y() + bar.get_height() / 2.0,
            f" ${width/1e6:.2f}M" if width >= 1e6 else f" ${width/1e3:.0f}K",
            ha="left",
            va="center",
            fontsize=7,
            fontweight="bold",
        )

    ax2.xaxis.set_major_formatter(
        plt.FuncFormatter(
            lambda x, p: f"${x/1e6:.1f}M" if x >= 1e6 else f"${x/1e3:.0f}K"
        )
    )

    plt.tight_layout()
    plt.savefig(_out_path("top_recipients.png", output_dir), dpi=300, bbox_inches="tight")
    plt.close()


def plot_wallet_spending(df: pd.DataFrame, output_dir: Path = Path("plots")) -> None:
    """Create visualizations for spending by wallet (From field)."""
    fig = plt.figure(figsize=(20, 12))
    gs = fig.add_gridspec(2, 2, hspace=0.3, wspace=0.3)

    wallet_spending = df.groupby("From").agg(
        {"Value": ["sum", "count"], "Transaction Hash": "nunique"}
    )
    wallet_spending.columns = ["Total_Value", "Transaction_Count", "Unique_Txns"]
    wallet_spending = wallet_spending.sort_values("Total_Value", ascending=False)

    ax1 = fig.add_subplot(gs[0, :])
    colors = plt.cm.plasma(np.linspace(0.2, 0.9, len(wallet_spending)))
    bars1 = ax1.barh(
        range(len(wallet_spending)),
        wallet_spending["Total_Value"].values,
        color=colors,
        edgecolor="black",
        linewidth=1.2,
    )

    ax1.set_xscale("log")
    ax1.set_yticks(range(len(wallet_spending)))
    ax1.set_yticklabels(wallet_spending.index, fontsize=11, fontweight="bold")
    ax1.set_xlabel("Total Spent (USD) - Log Scale", fontsize=12, fontweight="bold")
    ax1.set_title("Total Spending by Wallet (From Field)", fontsize=16, fontweight="bold", pad=20)
    ax1.grid(True, alpha=0.3, axis="x", which="both")

    for bar in bars1:
        width = bar.get_width()
        ax1.text(
            width * 1.2,
            bar.get_y() + bar.get_height() / 2.0,
            f"${width/1e6:.2f}M" if width >= 1e6 else f"${width/1e3:.0f}K",
            ha="left",
            va="center",
            fontsize=10,
            fontweight="bold",
        )

    from matplotlib.ticker import FuncFormatter

    def log_formatter(x, p):
        if x >= 1e6:
            return f"${x/1e6:.0f}M"
        if x >= 1e3:
            return f"${x/1e3:.0f}K"
        return f"${x:.0f}"

    ax1.xaxis.set_major_formatter(FuncFormatter(log_formatter))

    ax2 = fig.add_subplot(gs[1, 0])
    total_spending = wallet_spending["Total_Value"].sum()
    significant_wallets = wallet_spending[wallet_spending["Total_Value"] / total_spending > 0.005]
    other_value = wallet_spending[
        wallet_spending["Total_Value"] / total_spending <= 0.005
    ]["Total_Value"].sum()

    if other_value > 0:
        plot_data = pd.concat([significant_wallets["Total_Value"], pd.Series({"Other": other_value})])
    else:
        plot_data = significant_wallets["Total_Value"]

    colors_pie = plt.cm.Set3(np.linspace(0, 1, len(plot_data)))
    wedges, texts, autotexts = ax2.pie(
        plot_data.values,
        labels=plot_data.index,
        autopct="%1.1f%%",
        colors=colors_pie,
        startangle=90,
        textprops={"fontsize": 9},
    )

    for autotext in autotexts:
        autotext.set_color("white")
        autotext.set_fontweight("bold")
        autotext.set_fontsize(8)

    ax2.set_title("Wallet Spending Distribution", fontsize=14, fontweight="bold", pad=20)

    ax3 = fig.add_subplot(gs[1, 1])
    wallet_txn_counts = wallet_spending.sort_values("Transaction_Count", ascending=True)
    colors3 = plt.cm.coolwarm(np.linspace(0.2, 0.9, len(wallet_txn_counts)))

    bars3 = ax3.barh(
        range(len(wallet_txn_counts)),
        wallet_txn_counts["Transaction_Count"].values,
        color=colors3,
        edgecolor="black",
        linewidth=1,
    )

    ax3.set_yticks(range(len(wallet_txn_counts)))
    ax3.set_yticklabels(wallet_txn_counts.index, fontsize=10)
    ax3.set_xlabel("Number of Transactions", fontsize=11, fontweight="bold")
    ax3.set_title("Transaction Count by Wallet", fontsize=14, fontweight="bold", pad=20)
    ax3.grid(True, alpha=0.3, axis="x")

    for bar in bars3:
        width = bar.get_width()
        ax3.text(
            width,
            bar.get_y() + bar.get_height() / 2.0,
            f" {int(width):,}",
            ha="left",
            va="center",
            fontsize=9,
            fontweight="bold",
        )

    plt.savefig(_out_path("wallet_spending.png", output_dir), dpi=300, bbox_inches="tight")
    plt.close()


def plot_wallet_flow(df: pd.DataFrame, output_dir: Path = Path("plots")) -> None:
    """Create a grouped bar visualization showing flow from wallets to top categories."""
    fig, ax = plt.subplots(figsize=(16, 12))

    top_wallets = df.groupby("From")["Value"].sum().nlargest(5).index
    wallet_category_data = []

    for wallet in top_wallets:
        wallet_data = df[df["From"] == wallet]
        top_categories = wallet_data.groupby("Category")["Value"].sum().nlargest(5)
        for category, value in top_categories.items():
            wallet_category_data.append({"Wallet": wallet, "Category": category, "Value": value})

    flow_df = pd.DataFrame(wallet_category_data)
    wallets = flow_df["Wallet"].unique()
    x_pos = np.arange(len(wallets))
    bar_width = 0.15

    categories = flow_df["Category"].unique()
    colors = plt.cm.tab20(np.linspace(0, 1, len(categories)))

    for i, category in enumerate(categories):
        values = []
        for wallet in wallets:
            wallet_cat_data = flow_df[(flow_df["Wallet"] == wallet) & (flow_df["Category"] == category)]
            values.append(wallet_cat_data["Value"].iloc[0] if len(wallet_cat_data) > 0 else 0)
        if sum(values) > 0:
            ax.bar(
                x_pos + i * bar_width,
                values,
                bar_width,
                label=category,
                color=colors[i],
                edgecolor="black",
                linewidth=0.8,
            )

    ax.set_xlabel("Wallet", fontsize=13, fontweight="bold")
    ax.set_ylabel("Total Value (USD)", fontsize=13, fontweight="bold")
    ax.set_title("Top 5 Spending Categories by Top 5 Wallets", fontsize=16, fontweight="bold", pad=20)
    ax.set_xticks(x_pos + bar_width * (len(categories) - 1) / 2)
    ax.set_xticklabels(wallets, rotation=15, ha="right", fontsize=11)
    ax.legend(loc="upper right", fontsize=9, framealpha=0.95, ncol=2)
    ax.grid(True, alpha=0.3, axis="y")
    ax.yaxis.set_major_formatter(
        plt.FuncFormatter(
            lambda x, p: f"${x/1e6:.1f}M" if x >= 1e6 else f"${x/1e3:.0f}K"
        )
    )

    plt.tight_layout()
    plt.savefig(_out_path("wallet_category_flow.png", output_dir), dpi=300, bbox_inches="tight")
    plt.close()


def plot_wallet_unique_projects_over_time(df: pd.DataFrame, output_dir: Path = Path("plots")) -> None:
    """Show the number of unique projects funded by each wallet over time."""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(16, 14))

    excluded_recipients = ["DAO Wallet", "Airdrop"]
    df_filtered = df[~df["To"].isin(excluded_recipients)].copy()
    top_wallets = df.groupby("From")["Value"].sum().nlargest(7).index.tolist()

    colors_wallets = plt.cm.tab10(np.linspace(0, 1, len(top_wallets)))

    for idx, wallet in enumerate(top_wallets):
        wallet_data = df_filtered[df_filtered["From"] == wallet].copy().sort_values("Date")
        unique_recipients = []
        seen_recipients = set()
        for _, row in wallet_data.iterrows():
            seen_recipients.add(row["To"])
            unique_recipients.append(len(seen_recipients))
        wallet_data["Cumulative_Unique"] = unique_recipients

        monthly = (
            wallet_data.set_index("Date")
            .resample("ME")
            .agg({"Cumulative_Unique": "last"})
            .ffill()
        )
        ax1.plot(
            monthly.index,
            monthly["Cumulative_Unique"],
            marker="o",
            linewidth=2.5,
            markersize=4,
            label=wallet,
            color=colors_wallets[idx],
            alpha=0.8,
        )

    ax1.set_xlabel("Date", fontsize=12, fontweight="bold")
    ax1.set_ylabel("Cumulative Unique Projects Funded", fontsize=12, fontweight="bold")
    ax1.set_title(
        "Cumulative Unique Projects Funded by Wallet Over Time",
        fontsize=16,
        fontweight="bold",
        pad=20,
    )
    ax1.legend(loc="upper left", fontsize=10, framealpha=0.95)
    ax1.grid(True, alpha=0.3)
    ax1.tick_params(axis="x", rotation=45)

    df_filtered["Quarter"] = df_filtered["Date"].dt.to_period("Q")
    quarterly_new_projects = []

    for wallet in top_wallets:
        wallet_data = df_filtered[df_filtered["From"] == wallet].copy().sort_values("Date")
        seen_overall = set()
        quarterly_counts = {}
        for quarter in sorted(wallet_data["Quarter"].unique()):
            quarter_data = wallet_data[wallet_data["Quarter"] == quarter]
            recipients_this_quarter = set(quarter_data["To"].unique())
            new_recipients = recipients_this_quarter - seen_overall
            quarterly_counts[str(quarter)] = len(new_recipients)
            seen_overall.update(recipients_this_quarter)
        for quarter, count in quarterly_counts.items():
            quarterly_new_projects.append(
                {"Wallet": wallet, "Quarter": quarter, "New_Projects": count}
            )

    quarterly_df = pd.DataFrame(quarterly_new_projects)
    quarters = sorted(quarterly_df["Quarter"].unique())
    x_pos = np.arange(len(quarters))
    bar_width = 0.12

    for idx, wallet in enumerate(top_wallets):
        wallet_quarters = quarterly_df[quarterly_df["Wallet"] == wallet]
        values = [
            wallet_quarters[wallet_quarters["Quarter"] == q]["New_Projects"].iloc[0]
            if len(wallet_quarters[wallet_quarters["Quarter"] == q]) > 0
            else 0
            for q in quarters
        ]
        ax2.bar(
            x_pos + idx * bar_width,
            values,
            bar_width,
            label=wallet,
            color=colors_wallets[idx],
            alpha=0.8,
            edgecolor="black",
            linewidth=0.5,
        )

    ax2.set_xlabel("Quarter", fontsize=12, fontweight="bold")
    ax2.set_ylabel("Number of New Unique Projects", fontsize=12, fontweight="bold")
    ax2.set_title(
        "New Unique Projects Funded per Quarter by Wallet",
        fontsize=16,
        fontweight="bold",
        pad=20,
    )
    ax2.set_xticks(x_pos + bar_width * (len(top_wallets) - 1) / 2)
    ax2.set_xticklabels(quarters, rotation=45, ha="right", fontsize=9)
    ax2.legend(loc="upper left", fontsize=9, framealpha=0.95, ncol=2)
    ax2.grid(True, alpha=0.3, axis="y")

    plt.tight_layout()
    plt.savefig(
        _out_path("wallet_unique_projects_timeline.png", output_dir),
        dpi=300,
        bbox_inches="tight",
    )
    plt.close()


def plot_wallet_diversity_metrics(df: pd.DataFrame, output_dir: Path = Path("plots")) -> None:
    """Analyze funding diversity metrics for each wallet."""
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(18, 14))

    excluded_recipients = ["DAO Wallet", "Airdrop"]
    df_filtered = df[~df["To"].isin(excluded_recipients)].copy()
    top_wallets = df.groupby("From")["Value"].sum().nlargest(8).index.tolist()

    wallet_metrics = []
    for wallet in top_wallets:
        wallet_data = df_filtered[df_filtered["From"] == wallet]
        unique_projects = wallet_data["To"].nunique()
        if unique_projects == 0:
            continue
        wallet_metrics.append(
            {
                "Wallet": wallet,
                "Unique_Projects": unique_projects,
                "Total_Spent": wallet_data["Value"].sum(),
                "Avg_Per_Project": wallet_data["Value"].sum() / unique_projects,
                "Total_Transactions": len(wallet_data),
                "Transactions_Per_Project": len(wallet_data) / unique_projects,
            }
        )

    metrics_df = pd.DataFrame(wallet_metrics).sort_values("Unique_Projects", ascending=False)

    colors1 = plt.cm.viridis(np.linspace(0.2, 0.9, len(metrics_df)))
    bars1 = ax1.barh(
        range(len(metrics_df)),
        metrics_df["Unique_Projects"].values,
        color=colors1,
        edgecolor="black",
        linewidth=1,
    )
    ax1.set_yticks(range(len(metrics_df)))
    ax1.set_yticklabels(metrics_df["Wallet"].values, fontsize=10)
    ax1.set_xlabel("Number of Unique Projects", fontsize=11, fontweight="bold")
    ax1.set_title("Total Unique Projects Funded by Wallet", fontsize=14, fontweight="bold", pad=15)
    ax1.grid(True, alpha=0.3, axis="x")
    for bar in bars1:
        width = bar.get_width()
        ax1.text(
            width,
            bar.get_y() + bar.get_height() / 2.0,
            f" {int(width)}",
            ha="left",
            va="center",
            fontsize=10,
            fontweight="bold",
        )

    metrics_df_sorted = metrics_df.sort_values("Avg_Per_Project", ascending=False)
    colors2 = plt.cm.plasma(np.linspace(0.2, 0.9, len(metrics_df_sorted)))
    bars2 = ax2.barh(
        range(len(metrics_df_sorted)),
        metrics_df_sorted["Avg_Per_Project"].values,
        color=colors2,
        edgecolor="black",
        linewidth=1,
    )
    ax2.set_yticks(range(len(metrics_df_sorted)))
    ax2.set_yticklabels(metrics_df_sorted["Wallet"].values, fontsize=10)
    ax2.set_xlabel("Average Spending per Project (USD)", fontsize=11, fontweight="bold")
    ax2.set_title("Average Funding per Project by Wallet", fontsize=14, fontweight="bold", pad=15)
    ax2.grid(True, alpha=0.3, axis="x")
    ax2.set_xscale("log")
    for bar in bars2:
        width = bar.get_width()
        ax2.text(
            width * 1.2,
            bar.get_y() + bar.get_height() / 2.0,
            f"${width/1e6:.2f}M" if width >= 1e6 else f"${width/1e3:.0f}K",
            ha="left",
            va="center",
            fontsize=9,
            fontweight="bold",
        )

    ax3.scatter(
        metrics_df["Unique_Projects"],
        metrics_df["Total_Spent"] / 1e6,
        s=200,
        alpha=0.7,
        c=range(len(metrics_df)),
        cmap="coolwarm",
        edgecolors="black",
        linewidth=1.5,
    )
    for _, row in metrics_df.iterrows():
        ax3.annotate(
            row["Wallet"],
            (row["Unique_Projects"], row["Total_Spent"] / 1e6),
            xytext=(5, 5),
            textcoords="offset points",
            fontsize=9,
            fontweight="bold",
        )
    ax3.set_xlabel("Number of Unique Projects Funded", fontsize=11, fontweight="bold")
    ax3.set_ylabel("Total Spent (Millions USD)", fontsize=11, fontweight="bold")
    ax3.set_title("Funding Diversity: Projects vs. Amount", fontsize=14, fontweight="bold", pad=15)
    ax3.grid(True, alpha=0.3)

    metrics_df_sorted_txn = metrics_df.sort_values("Transactions_Per_Project", ascending=False)
    colors4 = plt.cm.coolwarm(np.linspace(0.2, 0.9, len(metrics_df_sorted_txn)))
    bars4 = ax4.barh(
        range(len(metrics_df_sorted_txn)),
        metrics_df_sorted_txn["Transactions_Per_Project"].values,
        color=colors4,
        edgecolor="black",
        linewidth=1,
    )
    ax4.set_yticks(range(len(metrics_df_sorted_txn)))
    ax4.set_yticklabels(metrics_df_sorted_txn["Wallet"].values, fontsize=10)
    ax4.set_xlabel("Average Transactions per Project", fontsize=11, fontweight="bold")
    ax4.set_title(
        "Engagement: Transactions per Project by Wallet", fontsize=14, fontweight="bold", pad=15
    )
    ax4.grid(True, alpha=0.3, axis="x")
    for bar in bars4:
        width = bar.get_width()
        ax4.text(
            width,
            bar.get_y() + bar.get_height() / 2.0,
            f" {width:.1f}",
            ha="left",
            va="center",
            fontsize=9,
            fontweight="bold",
        )

    plt.tight_layout()
    plt.savefig(_out_path("wallet_diversity_metrics.png", output_dir), dpi=300, bbox_inches="tight")
    plt.close()


def plot_category_timeline(df: pd.DataFrame, output_dir: Path = Path("plots")) -> None:
    """Create a stacked area chart showing category spending over time."""
    fig, ax = plt.subplots(figsize=(14, 8))

    monthly_category = df.groupby(["Month", "Category"])["Value"].sum().reset_index()
    pivot_data = monthly_category.pivot(index="Month", columns="Category", values="Value").fillna(0)
    pivot_data.index = pivot_data.index.astype(str)

    colors = sns.color_palette("husl", len(pivot_data.columns))
    ax.stackplot(
        range(len(pivot_data)),
        *[pivot_data[col].values for col in pivot_data.columns],
        labels=pivot_data.columns,
        colors=colors,
        alpha=0.8,
    )

    ax.set_xticks(range(len(pivot_data)))
    ax.set_xticklabels(pivot_data.index, rotation=45)
    ax.set_xlabel("Month", fontsize=12)
    ax.set_ylabel("Total Value (USD)", fontsize=12)
    ax.set_title("Monthly Spending by Category (Stacked)", fontsize=16, fontweight="bold", pad=20)
    ax.legend(loc="upper left", fontsize=9, framealpha=0.9)
    ax.grid(True, alpha=0.3)
    ax.yaxis.set_major_formatter(
        plt.FuncFormatter(
            lambda x, p: f"${x/1e6:.1f}M" if x >= 1e6 else f"${x/1e3:.0f}K"
        )
    )

    plt.tight_layout()
    plt.savefig(_out_path("category_timeline.png", output_dir), dpi=300, bbox_inches="tight")
    plt.close()


def plot_transaction_count_analysis(df: pd.DataFrame, output_dir: Path = Path("plots")) -> None:
    """Analyze and visualize transaction counts."""
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))

    monthly_counts = df.groupby("Month").size().reset_index(name="count")
    monthly_counts["Month"] = monthly_counts["Month"].astype(str)
    ax1.bar(
        range(len(monthly_counts)),
        monthly_counts["count"],
        color="#FF6B6B",
        edgecolor="black",
        linewidth=1,
        alpha=0.8,
    )
    ax1.set_xticks(range(len(monthly_counts)))
    ax1.set_xticklabels(monthly_counts["Month"], rotation=45)
    ax1.set_xlabel("Month", fontsize=11)
    ax1.set_ylabel("Number of Transactions", fontsize=11)
    ax1.set_title("Transaction Count by Month", fontsize=14, fontweight="bold")
    ax1.grid(True, alpha=0.3, axis="y")

    category_counts = df["Category"].value_counts().sort_values(ascending=True)
    ax2.barh(
        range(len(category_counts)),
        category_counts.values,
        color="#4ECDC4",
        edgecolor="black",
        linewidth=1,
        alpha=0.8,
    )
    ax2.set_yticks(range(len(category_counts)))
    ax2.set_yticklabels(category_counts.index, fontsize=10)
    ax2.set_xlabel("Number of Transactions", fontsize=11)
    ax2.set_title("Transaction Count by Category", fontsize=14, fontweight="bold")
    ax2.grid(True, alpha=0.3, axis="x")

    avg_by_category = df.groupby("Category")["Value"].mean().sort_values(ascending=True)
    ax3.barh(
        range(len(avg_by_category)),
        avg_by_category.values,
        color="#45B7D1",
        edgecolor="black",
        linewidth=1,
        alpha=0.8,
    )
    ax3.set_yticks(range(len(avg_by_category)))
    ax3.set_yticklabels(avg_by_category.index, fontsize=10)
    ax3.set_xlabel("Average Value (USD)", fontsize=11)
    ax3.set_title("Average Transaction Value by Category", fontsize=14, fontweight="bold")
    ax3.grid(True, alpha=0.3, axis="x")
    ax3.xaxis.set_major_formatter(
        plt.FuncFormatter(lambda x, p: f"${x/1e3:.0f}K" if x >= 1e3 else f"${x:.0f}")
    )

    values = df["Value"].values
    q99 = np.percentile(values, 99)
    filtered_values = values[values <= q99]
    ax4.hist(
        filtered_values,
        bins=50,
        color="#FFA07A",
        edgecolor="black",
        linewidth=0.5,
        alpha=0.8,
    )
    ax4.set_xlabel("Transaction Value (USD)", fontsize=11)
    ax4.set_ylabel("Frequency", fontsize=11)
    ax4.set_title("Transaction Value Distribution (99th percentile)", fontsize=14, fontweight="bold")
    ax4.grid(True, alpha=0.3, axis="y")
    ax4.xaxis.set_major_formatter(
        plt.FuncFormatter(lambda x, p: f"${x/1e3:.0f}K" if x >= 1e3 else f"${x:.0f}")
    )

    plt.tight_layout()
    plt.savefig(_out_path("transaction_analysis.png", output_dir), dpi=300, bbox_inches="tight")
    plt.close()
