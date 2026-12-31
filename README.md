# SFO Airport Passenger Analysis

**Monthly Traffic Trends and Recovery vs 2019**

Three-view Tableau dashboard of SFO monthly airline-reported passenger traffic, terminal mix, data quality, and forecast backtesting. Built for operations analytics roles that need clear recovery tracking, segment mix, and validated forecasting.

## Executive Summary

August 2026 enplaned plus deplaned passengers reached 5,007,942, up 4.0% from the same month in 2025 and equal to 87.3% of August 2019. Trailing twelve-month volume stands at 55.1 million. Transit is tracked separately and is not added into the E+D total. The dashboard shows the long-term recovery path, terminal composition, and a held-out SARIMA forecast that beat a seasonal-naive baseline on 2025 data.

## Views

- Executive Overview: latest-month KPIs, full trend with 2019 average reference, and recovery bars versus the same month in 2019.
- Terminal and Segment Mix: five-year terminal composition and domestic versus international comparison.
- Data Quality and Forecast: ten automated checks and a shaded 80% prediction interval on the held-out 2025 backtest.

## August 2026 Highlights

E+D: 5,007,942  
Same-month growth: +4.0%  
Recovery versus August 2019: 87.3%  
Trailing 12 months: 55.1M  
International share: 27.9%

Transit is excluded from E+D.

## Forecast Versions

This repository contains two SARIMA backtests. They use the same traffic data and model structure, SARIMA(0,1,1)(0,1,1)12 on log passengers with training data from January 2010. They differ in how they treat the pandemic.

| | Dashboard forecast | Notebook forecast |
|---|---|---|
| Pandemic months | March 2020 to February 2022 treated as missing | Kept in the training data |
| Files | `forecast_backtest.csv`, `forecast_scores.csv` | `forecast_backtests.csv`, `forecast_metrics.csv` |
| 2025 error, one month ahead | **2.30%** | 5.66% |
| Seasonal-naive baseline | 4.39% | 4.39% |

Error is WAPE: total absolute error divided by total passengers, over the 12 months of 2025.

The notebook also tests a version that keeps the pandemic months and adds pandemic adjustment terms. The notebook's selection rule chose that version. Its 2025 error was 4.88%, which did not beat the baseline.

**Limits**

- The dashboard result depends on leaving out the pandemic months. With those months included, the same model does worse than the baseline.
- The advantage is not consistent at longer range. Three months ahead, the dashboard model's error was 3.46% against 4.39% in 2025, but 2.27% against 2.23% for January to August 2026.
- The notebook does not generate the dashboard forecast. Run `python scripts/reproduce_dashboard_forecast.py` to reproduce it. The script was written on December 31, 2026 from the saved results, and its error rates match them to within 0.01 percentage points.

## Screenshots

![Executive Overview](docs/screenshots/executive-overview.png)

![Terminal and Segment Mix](docs/screenshots/terminal-mix.png)

![Data Quality and Forecast](docs/screenshots/forecast-backtest.png)

## Links

Tableau Public: [sfo-fellows](https://public.tableau.com/app/profile/sileshi.hirpa1285/viz/sfo-fellows/ExecutiveOverview?publish=yes)

## Workbook and Notebook

Open `tableau/sfo-fellows.twbx` in Tableau. Extracts are in `extracts/`.

Full end-to-end analysis notebook: [notebooks/SFO_Passenger_Operations_End_to_End.ipynb](notebooks/SFO_Passenger_Operations_End_to_End.ipynb)

The notebook covers data preparation, validation, KPI construction, terminal and segment analysis, and its own forecast backtest. The dashboard forecast is a separate version, explained under [Forecast Versions](#forecast-versions).

## Status

Month filter is linked across the three views. Validation checks use the pipeline's data_quality.csv. The 80% interval is shown as a shaded band.
