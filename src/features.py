"""Feature helpers that respect the one-week-ahead forecasting rule.

Rule: a prediction for a slot on day D is made on day D-7, so it may only use
information that existed on D-7 (schedule/programme metadata, and audience data up to D-7).
"""
import numpy as np
import pandas as pd

from src.data import BASELINE, CHANNELS, TARGET

LAG_DAYS = 7

# Czech public holidays + Christmas Eve / New Year's Eve, for the period covered by the data.
_EASTER = {2022: "2022-04-17", 2023: "2023-04-09", 2024: "2024-03-31"}
_FIXED = ["01-01", "05-01", "05-08", "07-05", "07-06", "09-28", "10-28", "11-17", "12-24", "12-25", "12-26", "12-31"]
HOLIDAYS = pd.DatetimeIndex(
    [f"{y}-{md}" for y in _EASTER for md in _FIXED]
    + [d for y, e in _EASTER.items() for d in (pd.Timestamp(e) - pd.Timedelta(days=2), pd.Timestamp(e) + pd.Timedelta(days=1))]
).normalize()

F_NUM = ["f_1", "f_2", "f_3", "f_4", "f_5", "f_6", "f_7", "f_8", "f_9", "f_12"]
F_CAT = ["f_10", "f_11"]


def baseline_asof(df: pd.DataFrame, lag_days: int = LAG_DAYS, tol_min: int = 15) -> pd.Series:
    """The 3-month baseline as it was known `lag_days` before each slot.

    For each row (channel c, date D, time-of-day m) take the baseline value of the most
    recent row of the same channel dated on or before D - lag_days whose time of day is
    within `tol_min` minutes of m (closest time of day on that date). Returns NaN when
    nothing qualifies.
    """
    out = pd.Series(np.nan, index=df.index, dtype=float)
    for c in CHANNELS:
        own = df[df.channel_id == c]
        ref = own[["date", "minute_of_day", BASELINE]].rename(
            columns={"date": "ref_date", "minute_of_day": "ref_min", BASELINE: "b_ref"})
        for m, grp in own.groupby("minute_of_day"):
            cand = ref[(ref.ref_min - m).abs() <= tol_min]
            if cand.empty:
                continue
            # one candidate per date: the closest time of day
            cand = (cand.assign(dm=(cand.ref_min - m).abs())
                        .sort_values(["ref_date", "dm"])
                        .drop_duplicates("ref_date", keep="first")
                        .sort_values("ref_date"))
            q = grp[["date"]].assign(cut=grp.date - pd.Timedelta(days=lag_days)).sort_values("cut")
            hit = pd.merge_asof(q.reset_index(), cand[["ref_date", "b_ref"]],
                                left_on="cut", right_on="ref_date", direction="backward")
            out.loc[hit["index"].values] = hit["b_ref"].values
    return out


def weekday_hour_history(df: pd.DataFrame, weeks: int = 12, lag_days: int = LAG_DAYS) -> pd.DataFrame:
    """Weekday-aware history: the channel's average share at this weekday and hour over the
    previous `weeks` occurrences, using only days at least `lag_days` before the slot.

    Returned as two columns: the average share and the same average expressed relative to
    the 3-month baseline of those days (how much this weekday/hour usually beats the baseline).
    """
    daily = (df.assign(gap=df[TARGET] - df[BASELINE])
               .groupby(["channel_id", "dow", "hour", "date"], as_index=False)[[TARGET, "gap"]].mean()
               .sort_values("date"))
    parts = []
    for _, g in daily.groupby(["channel_id", "dow", "hour"]):
        g = g.copy()
        # same weekday => previous occurrences are >= 7 days earlier; shift(1) drops the current day
        assert lag_days <= 7
        g["wh_share"] = g[TARGET].shift(1).rolling(weeks, min_periods=3).mean()
        g["wh_gap"] = g["gap"].shift(1).rolling(weeks, min_periods=3).mean()
        parts.append(g[["channel_id", "dow", "hour", "date", "wh_share", "wh_gap"]])
    hist = pd.concat(parts)
    return df[["channel_id", "dow", "hour", "date"]].merge(hist, how="left").set_index(df.index)[["wh_share", "wh_gap"]]


def title_history(df: pd.DataFrame, lag_days: int = LAG_DAYS) -> pd.DataFrame:
    """For recurring titles: how the same title did on earlier airings (>= lag_days before).

    A 'title' is a channel + the descriptor combination (f_2, f_3, f_4), which is fixed per title
    (EDA §3.3). Returns the average past gap vs baseline and the number of past airings.
    """
    out = pd.DataFrame(index=df.index, columns=["title_gap", "title_n"], dtype=float)
    for c in CHANNELS:
        key = [f"ch{c}__f_2", f"ch{c}__f_3", f"ch{c}__f_4"]
        own = df[(df.channel_id == c)].dropna(subset=key)
        own = own.assign(title=own.groupby(key).ngroup(), gap=own[TARGET] - own[BASELINE])
        per_airing = (own.groupby(["title", "main_ident"], as_index=False)
                         .agg(date=("date", "first"), gap=("gap", "mean"))
                         .sort_values("date"))
        per_airing["cum_gap"] = per_airing.groupby("title")["gap"].cumsum()
        per_airing["cum_n"] = per_airing.groupby("title").cumcount() + 1
        q = own[["title", "date"]].assign(cut=own.date - pd.Timedelta(days=lag_days)).reset_index().sort_values("cut")
        hit = pd.merge_asof(q, per_airing[["title", "date", "cum_gap", "cum_n"]].rename(columns={"date": "ref_date"}),
                            left_on="cut", right_on="ref_date", by="title", direction="backward")
        out.loc[hit["index"].values, "title_gap"] = (hit.cum_gap / hit.cum_n).values
        out.loc[hit["index"].values, "title_n"] = hit.cum_n.fillna(0).values
    out["title_n"] = out["title_n"].fillna(0)
    return out


def build_features(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Model table: one row per (timeslot, channel) with only inputs known 7 days ahead.

    Returns the table and a dict mapping feature *groups* to column names (used for
    importance-by-group and ablations).
    """
    X = pd.DataFrame(index=df.index)

    # level: honest baseline + weekday-aware history
    X["baseline_lag7"] = baseline_asof(df)
    X[["wh_share", "wh_gap"]] = weekday_hour_history(df)

    # calendar
    X["channel"] = df["channel_id"].astype("category")
    X["minute_of_day"] = df["minute_of_day"]
    X["dow"] = df["dow"]
    X["month"] = df["month"]
    X["day_of_year"] = df["t"].dt.dayofyear
    X["holiday"] = df["date"].isin(HOLIDAYS).astype(int)
    X["xmas_period"] = ((df.t.dt.month == 12) & (df.t.dt.day >= 20) | (df.t.dt.month == 1) & (df.t.dt.day <= 1)).astype(int)

    # what the channel being predicted airs ("own_*"), picked from its chX__ columns
    for f in F_NUM:
        X[f"own_{f}"] = np.select([df.channel_id == c for c in CHANNELS],
                                  [pd.to_numeric(df[f"ch{c}__{f}"], errors="coerce") for c in CHANNELS], np.nan)
    for f in F_CAT:
        vals = np.select([df.channel_id == c for c in CHANNELS],
                         [df[f"ch{c}__{f}"].astype(object).fillna("NA") for c in CHANNELS], "NA")
        X[f"own_{f}"] = pd.Categorical(vals)
    X[["title_gap", "title_n"]] = title_history(df)

    # what every channel airs in the slot (the competition context; includes own channel's columns)
    comp_cols = []
    for c in CHANNELS:
        for f in F_NUM:
            col = f"ch{c}__{f}"
            if df[col].notna().any():
                X[col] = pd.to_numeric(df[col], errors="coerce")
                comp_cols.append(col)
        for f in F_CAT:
            col = f"ch{c}__{f}"
            if df[col].notna().any():
                X[col] = df[col].astype(object).fillna("NA").astype("category")
                comp_cols.append(col)

    groups = {
        "baseline (7 days old)": ["baseline_lag7"],
        "weekday × hour history": ["wh_share", "wh_gap"],
        "calendar": ["channel", "minute_of_day", "dow", "month", "day_of_year", "holiday", "xmas_period"],
        "own programme": [f"own_{f}" for f in F_NUM + F_CAT],
        "title history": ["title_gap", "title_n"],
        "all channels' programmes": comp_cols,
    }
    return X, groups
