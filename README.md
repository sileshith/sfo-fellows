# SFO Fellows

A three-view Tableau dashboard of SFO monthly airline-reported passenger data, terminal mix, data quality and forecast backtesting.

## Views
- Executive Overview: passenger trend, recovery and latest-month KPIs.
- Terminal and Segment Mix: terminal shares and domestic versus international traffic.
- Data Quality and Forecast: validation checks and a held-out 2025 SARIMA backtest.

## August 2026
E+D: 5,007,942; same-month growth: +4.0%; recovery versus August 2019: 87.3%; trailing 12 months: 55.1M. Transit is excluded from E+D.

## Executive Overview screenshot
[Screenshot placeholder]

## Workbook
Open `tableau/sfo-fellows.twbx` in Tableau. Extracts are in `extracts/`.

## Status
The 80% interval is shown as a shaded band. The Month filter is linked across the three views. Validation checks use the pipeline's data_quality.csv.