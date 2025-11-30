from pathlib import Path
from typing import Union

import pandas as pd


DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_ledger(filepath: Union[str, Path] = DATA_DIR / "281125-big_picture_ledger.csv") -> pd.DataFrame:
    """Load and preprocess the ledger data from the data directory."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"Ledger file not found at {path}")

    df = pd.read_csv(path)
    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.to_period("M")
    df["Quarter"] = df["Date"].dt.to_period("Q")
    df["Year"] = df["Date"].dt.year
    return df
