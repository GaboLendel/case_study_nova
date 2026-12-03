"""Model + honest walk-forward backtest.

Model: gradient-boosted trees predicting the *correction* to the 7-day-old baseline,
i.e. prediction = baseline_lag7 + correction.

Backtest: for each month M, train on rows dated <= (first day of M - 7 days) and predict all of M.
Every prediction is therefore made with information at least 7 days old (often more).
"""
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor

from src.data import TARGET

PARAMS = dict(learning_rate=0.05, max_iter=400, max_leaf_nodes=31, min_samples_leaf=40,
              l2_regularization=1.0, categorical_features="from_dtype", random_state=0)


def make_model(loss: str = "absolute_error", quantile: float | None = None) -> HistGradientBoostingRegressor:
    kw = dict(PARAMS, loss=loss)
    if loss == "quantile":
        kw["quantile"] = quantile
    return HistGradientBoostingRegressor(**kw)


def walk_forward(df: pd.DataFrame, X: pd.DataFrame, features: list[str], start: str = "2023-01-01",
                 lag_days: int = 7, loss: str = "absolute_error", quantile: float | None = None) -> pd.Series:
    """Out-of-sample predictions (share, in %) for every row from `start` on, month by month."""
    ok = X["baseline_lag7"].notna()
    y_corr = df[TARGET] - X["baseline_lag7"]
    pred = pd.Series(np.nan, index=df.index)
    months = pd.date_range(start, df.date.max(), freq="MS")
    for m in months:
        test = ok & (df.date >= m) & (df.date < m + pd.offsets.MonthBegin(1))
        train = ok & (df.date <= m - pd.Timedelta(days=lag_days))
        if not test.any():
            continue
        model = make_model(loss, quantile).fit(X.loc[train, features], y_corr[train])
        pred[test] = X.loc[test, "baseline_lag7"] + model.predict(X.loc[test, features])
    return pred.clip(lower=0)
