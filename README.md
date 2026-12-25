# fmcg-market-intelligence
FMCG sales analytics, brand performance and market intelligence using Python
# FMCG Market Intelligence

A Python-based FMCG analytics project for exploring sales performance, brand contribution and category trends.

## Objectives

- Analyse brand-wise sales performance.
- Calculate revenue and unit contribution.
- Compare category performance.
- Explore monthly sales trends.
- Prepare data for interactive dashboard development.

## Technology Stack

- Python
- Pandas
- NumPy
- Plotly
- Streamlit

## Project Structure

```text
fmcg-market-intelligence/
├── data/
│   └── sample/
│       └── sales.csv
├── src/
│   └── metrics.py
├── tests/
├── requirements.txt
└── README.md
```

## Getting Started

```bash
pip install -r requirements.txt
```

## Current Status

Starter implementation: brand-level revenue, unit and revenue-share calculations.

## Future Enhancements

- Category and monthly trend analysis
- MAT, YTD, QTD and MTD reporting
- Interactive Streamlit dashboard
- Data validation and automated testing

**Note:** Revenue share is calculated within the supplied dataset. It should not be interpreted as actual market share without representative market coverage and a validated market denominator.
