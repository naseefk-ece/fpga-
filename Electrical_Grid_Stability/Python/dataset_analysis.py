import pandas as pd

# Load original dataset
file_path = r"C:\Electrical_Grid_Stability\Dataset\Data_for_UCI_named.csv"

df = pd.read_csv(file_path)

# Display original dataset
print("\nFIRST FIVE ROWS:")
print(df.head())

# Dataset dimensions
print("\nDATASET SHAPE:")
print(df.shape)

# Column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# Data types
print("\nDATA TYPES:")
print(df.dtypes)

# Missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Duplicate rows
print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())

# Statistical information
print("\nSTATISTICAL SUMMARY:")
print(df.describe())

# Target class distribution
print("\nCLASS DISTRIBUTION:")
print(df["stabf"].value_counts())