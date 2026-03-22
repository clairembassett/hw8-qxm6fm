import pandas as pd

LOCAL = #filepath 

df = pd.read_csv(LOCAL)

# Basic Data Format Information
print(f"Shape: {df.shape}")        
print(f"Columns: {df.columns.tolist()}")
print(df.head())
print(df.isnull().sum())  
