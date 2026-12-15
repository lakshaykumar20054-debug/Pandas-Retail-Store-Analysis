"""Retail Store Data Analysis — run with: python analysis.py"""
import numpy as np
import pandas as pd

# Install: pip install numpy pandas matplotlib
df = pd.read_csv("retail_store.csv")
print("Dataset shape:", df.shape)
print("Missing values:\n", df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())

numeric = df.select_dtypes(include=np.number).to_numpy(dtype=float)
print("\nArray shape:", numeric.shape)
print("Column means:", np.mean(numeric, axis=0).round(2))
print("Column medians:", np.median(numeric, axis=0).round(2))
print("Column standard deviations:", np.std(numeric, axis=0).round(2))
print("Column minimums:", np.min(numeric, axis=0))
print("Column maximums:", np.max(numeric, axis=0))

# Min-max normalization (constant columns are protected from division by zero)
mins, maxs = np.min(numeric, axis=0), np.max(numeric, axis=0)
normalized = np.divide(numeric-mins, maxs-mins, out=np.zeros_like(numeric), where=(maxs-mins)!=0)
print("\nNormalized sample:\n", normalized[:5].round(3))
if numeric.shape[1] > 1:
    print("\nCorrelation matrix:\n", np.corrcoef(numeric, rowvar=False).round(3))
