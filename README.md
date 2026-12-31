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

## Screenshots

![Executive Overview](docs/screenshots/executive-overview.png)

![Terminal and Segment Mix](docs/screenshots/terminal-mix.png)

![Data Quality and Forecast](docs/screenshots/forecast-backtest.png)

## Links

Tableau Public: [sfo-fellows](https://public.tableau.com/app/profile/sileshi.hirpa1285/viz/sfo-fellows/ExecutiveOverview?publish=yes)

## Workbook and Notebook

Open `tableau/sfo-fellows.twbx` in Tableau. Extracts are in `extracts/`.

Full end-to-end analysis notebook: [notebooks/SFO_Passenger_Operations_End_to_End.ipynb](notebooks/SFO_Passenger_Operations_End_to_End.ipynb)

The notebook covers data preparation, validation, KPI construction, terminal and segment analysis, and the SARIMA backtest using current reproducible practices for airport operations analytics.

## Status

Month filter is linked across the three views. Validation checks use the pipeline's data_quality.csv. The 80% interval is shown as a shaded band.
