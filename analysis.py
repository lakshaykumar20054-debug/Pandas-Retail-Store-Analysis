"""Retail store analysis using the genuine UCI Online Retail transactions."""
from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parent
src=ROOT/"data"/"Online Retail.xlsx"; out=ROOT/"outputs"; out.mkdir(exist_ok=True)
if not src.exists(): raise FileNotFoundError("Run python prepare_data.py first.")
df=pd.read_excel(src,engine="openpyxl")
df["InvoiceDate"]=pd.to_datetime(df["InvoiceDate"],errors="coerce")
df["Quantity"]=pd.to_numeric(df["Quantity"],errors="coerce"); df["UnitPrice"]=pd.to_numeric(df["UnitPrice"],errors="coerce")
df["Revenue"]=df["Quantity"]*df["UnitPrice"]
cancel=df["InvoiceNo"].astype(str).str.startswith("C",na=False)
sales=df.loc[df.InvoiceDate.notna()&df.Quantity.gt(0)&df.UnitPrice.gt(0)&~cancel].copy()
sales["Month"]=sales.InvoiceDate.dt.to_period("M").astype(str)
monthly=sales.groupby("Month",as_index=False).agg(Revenue=("Revenue","sum"),Orders=("InvoiceNo","nunique"),Units=("Quantity","sum"))
countries=sales.groupby("Country",as_index=False).agg(Revenue=("Revenue","sum"),Orders=("InvoiceNo","nunique")).sort_values("Revenue",ascending=False)
products=sales.groupby(["StockCode","Description"],dropna=False,as_index=False).agg(Revenue=("Revenue","sum"),Units=("Quantity","sum")).sort_values("Revenue",ascending=False).head(20)
quality=pd.DataFrame({"Metric":["Source rows","Valid sales lines","Excluded rows","Cancelled invoice rows","Missing CustomerID among valid sales"],"Value":[len(df),len(sales),len(df)-len(sales),int(cancel.sum()),int(sales.CustomerID.isna().sum())]})
for name,data in [("clean_sales_lines",sales),("monthly_sales",monthly),("country_sales",countries),("top_products",products),("data_quality",quality)]: data.to_csv(out/f"{name}.csv",index=False)
print(f"Source rows: {len(df):,}; valid sales lines: {len(sales):,}")
print(f"Revenue: {sales.Revenue.sum():,.2f}; orders: {sales.InvoiceNo.nunique():,}; customers: {sales.CustomerID.nunique():,}")
print("Created 5 outputs. Revenue is not profit; no cost field exists.")
