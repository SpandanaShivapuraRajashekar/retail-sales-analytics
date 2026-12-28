import pandas as pd
import numpy as np
import sklearn

print("Project environment is ready!")
print("Pandas:", pd.__version__)
print("NumPy:", np.__version__)
print("Scikit-learn:", sklearn.__version__)

file_path = "data/raw/Online Retail.xlsx"

df = pd.read_excel(file_path)

print("\nDataset loaded successfully!")
print("Dataset shape:", df.shape)

print("\nFirst five records:")
print(df.head())

print("\nColumn names:")
print(df.columns.tolist())
