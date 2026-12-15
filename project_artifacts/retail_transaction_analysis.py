from pathlib import Path
import pandas as pd

source=Path("data/Online Retail.xlsx")
if not source.exists():
    raise FileNotFoundError("Download UCI Online Retail.xlsx: https://archive.ics.uci.edu/dataset/352/online+retail")
df=pd.read_excel(source)
df["InvoiceDate"]=pd.to_datetime(df["InvoiceDate"],errors="coerce")
df["IsCancellation"]=df["InvoiceNo"].astype("string").str.startswith("C",na=False)
df["LineSales"]=df["Quantity"]*df["UnitPrice"]
Path("outputs").mkdir(exist_ok=True)
quality=pd.DataFrame({"metric":["rows","duplicates","missing_customer_id","cancellations","nonpositive_quantity","nonpositive_price"],
 "value":[len(df),int(df.duplicated().sum()),int(df.CustomerID.isna().sum()),int(df.IsCancellation.sum()),int((df.Quantity<=0).sum()),int((df.UnitPrice<=0).sum())]})
quality.to_csv("outputs/data_quality_summary.csv",index=False)
valid=df.loc[(~df.IsCancellation)&(df.Quantity>0)&(df.UnitPrice>0)&df.InvoiceDate.notna()].copy()
valid["Month"]=valid.InvoiceDate.dt.to_period("M").astype(str)
valid.groupby("Month").agg(Sales=("LineSales","sum"),Units=("Quantity","sum"),Orders=("InvoiceNo","nunique")).to_csv("outputs/monthly_sales.csv")
valid.groupby("Country").agg(Sales=("LineSales","sum"),Orders=("InvoiceNo","nunique")).sort_values("Sales",ascending=False).to_csv("outputs/country_sales.csv")
valid.groupby("StockCode").agg(Product=("Description","first"),Units=("Quantity","sum"),Sales=("LineSales","sum")).sort_values("Sales",ascending=False).to_csv("outputs/product_sales.csv")
print(quality.to_string(index=False))