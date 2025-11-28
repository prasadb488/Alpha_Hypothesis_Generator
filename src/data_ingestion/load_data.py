"""Data ingestion helpers for CSVs.
"""
from pathlib import Path
import pandas as pd


def load_csv(path: str, index_col=None) -> pd.DataFrame:
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    return pd.read_csv(path, parse_dates=True, index_col=index_col)


def load_price(path: str) -> pd.DataFrame:
    return load_csv(path, index_col=0)


def load_volume(path: str) -> pd.DataFrame:
    return load_csv(path, index_col=0)


def load_sentiment(path: str) -> pd.DataFrame:
    return pd.read_csv(path)


def load_macro_calendar(path: str) -> pd.DataFrame:
    return load_csv(path, index_col=None)
