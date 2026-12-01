# Bitget-report-2
Bitget Report 2.


analysis.ipynb – Bitget Volume analysis 

macro-analysis.ipynb – Macro analysis

pull_bitget_xau_xag_volume.py – script to pull trading volume data

## Reproduce the archived volume report

```sh
python -m pip install -r requirements-local.txt
python local_volume_report.py data/bitget_xau_xag_volume_raw_20260228T073000Z.csv volume.html
```

The archival notebook and local command share the chart function. The command uses the checked-in market history and saves a self-contained HTML chart.
