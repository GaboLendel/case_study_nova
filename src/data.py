"""Load and clean the audience-share dataset.

One function, `load_clean`, is the single entry point used by notebooks and
model code so every analysis starts from the same cleaned table.
"""
from pathlib import Path

import pandas as pd

RAW_PATH = Path(__file__).resolve().parents[1] / "data" / "raw" / "data.csv"

TARGET = "share_15_54"
BASELINE = "share_15_54_3mo_mean"
CHANNELS = [3, 4, 9, 54]
NOVA = 3  # assumption: largest channel by share = TV Nova
CATEGORICAL_F = ["f_10", "f_11"]  # text columns (genre, country of origin)


def load_raw(path: Path = RAW_PATH) -> pd.DataFrame:
    return pd.read_csv(path, low_memory=False)


def load_clean(path: Path = RAW_PATH) -> pd.DataFrame:
    """Raw CSV -> deduplicated, typed, sorted table with calendar helper columns."""
    df = load_raw(path).drop_duplicates()

    # Exact duplicates are the only kind: after dropping them (timeslot, channel) is unique.
    assert not df.duplicated(["timeslot_datetime_from", "channel_id"]).any()

    df["t"] = pd.to_datetime(df["timeslot_datetime_from"])
    df["main_ident"] = df["main_ident"].astype("int64")

    for ch in CHANNELS:
        for f in CATEGORICAL_F:
            col = f"ch{ch}__{f}"
            df[col] = df[col].astype("string").astype("category")

    df["date"] = df["t"].dt.normalize()
    df["hour"] = df["t"].dt.hour
    df["minute_of_day"] = df["t"].dt.hour * 60 + df["t"].dt.minute
    df["dow"] = df["t"].dt.dayofweek  # 0 = Monday
    df["month"] = df["t"].dt.month

    return df.sort_values(["t", "channel_id"]).reset_index(drop=True)
