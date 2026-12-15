# Retail Store Analysis — Pandas

Dataset: UCI Online Retail (ID 352), https://archive.ics.uci.edu/dataset/352/online+retail, DOI https://doi.org/10.24432/C5BW33, CC BY 4.0. Historical transaction lines (2010–2011).

## Run
```bash
python -m pip install -r requirements.txt
python prepare_data.py
python analysis.py
```

Exports clean sales lines, monthly sales, country sales, top products and data-quality counts under outputs/. Cancelled invoices and non-positive quantity/price lines are excluded from sales metrics. Revenue = Quantity × UnitPrice; no product cost is supplied, so profit is not calculated.
