"""Reproduce the SARIMA error rates shown on the Tableau dashboard.

Model: SARIMA(0,1,1)(0,1,1)12 on log monthly passengers (enplaned + deplaned).
Training starts January 2010. March 2020 to February 2022 is treated as missing.
Each forecast uses only observations up to its forecast origin.

Requires: numpy, pandas, statsmodels
Run from any folder: python scripts/reproduce_dashboard_forecast.py
"""
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from statsmodels.tsa.statespace.sarimax import SARIMAX

DATA = Path(__file__).resolve().parents[1] / "data" / "data_sources"
MODEL = "SARIMA(0,1,1)(0,1,1)12"
BASELINE = "Seasonal naive (baseline)"
TOLERANCE = 0.05  # percentage points


def wape(actual, prediction):
    """Total absolute error as a percentage of total passengers."""
    return 100 * np.abs(prediction - actual).sum() / actual.sum()


def main():
    monthly = pd.read_csv(DATA / "kpi_monthly.csv", parse_dates=["month"])
    series = np.log(monthly.set_index("month")["ed"].astype(float).asfreq("MS"))
    series = series.loc["2010-01-01":]
    series.loc["2020-03-01":"2022-02-01"] = np.nan

    saved = pd.read_csv(DATA / "forecast_backtest.csv", parse_dates=["forecast_origin"])
    fits = {}

    def forecast(origin, horizon):
        if origin not in fits:
            model = SARIMAX(series.loc[:origin], order=(0, 1, 1), seasonal_order=(0, 1, 1, 12))
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                fits[origin] = model.fit(disp=False, maxiter=200)
        return float(np.exp(fits[origin].forecast(horizon).iloc[-1]))

    print(f"{'period':<12}{'months ahead':>13}{'n':>4}{'rerun':>9}{'saved':>9}{'baseline':>10}")
    matches = True
    for split, label in [("validation", "2024"), ("test", "2025"), ("holdout", "Jan-Aug 2026")]:
        for horizon in (1, 3):
            part = saved[(saved["split"] == split) & (saved["horizon"] == horizon)]
            rows = part[part["model"] == MODEL]
            naive = part[part["model"] == BASELINE]
            rerun = np.array([forecast(origin, horizon) for origin in rows["forecast_origin"]])
            actual = rows["actual"].to_numpy(dtype=float)
            new = wape(actual, rerun)
            old = wape(actual, rows["prediction"].to_numpy(dtype=float))
            base = wape(naive["actual"].to_numpy(dtype=float), naive["prediction"].to_numpy(dtype=float))
            matches &= abs(new - old) <= TOLERANCE
            print(f"{label:<12}{horizon:>13}{len(rows):>4}{new:>8.2f}%{old:>8.2f}%{base:>9.2f}%")

    if not matches:
        raise SystemExit("Rerun does not match the saved results.")
    print("Rerun matches the saved results.")


if __name__ == "__main__":
    main()
