
import pandas as pd

# Load original dataset
df = pd.read_csv(
    r"C:\Electrical_Grid_Stability\Data_for_UCI_named.csv"
)

print("Original shape:", df.shape)

# Check missing values
print("Missing values:", df.isnull().sum().sum())

# Remove missing values and duplicates
df = df.dropna()
df = df.drop_duplicates()

# Remove stability indicator to prevent target leakage
df = df.drop(columns=["stab"])

# Convert categorical labels to numerical labels
df["stabf"] = df["stabf"].map({
    "stable": 0,
    "unstable": 1
})

# Separate input features and target
X = df.drop(columns=["stabf"])
y = df["stabf"]

# Display preprocessed dataset
print("\nPREPROCESSED DATASET:")
print(df.head())

print("\nDataset shape:", df.shape)
print("Input features shape:", X.shape)
print("Target shape:", y.shape)

print("\nINPUT FEATURES:")
print(X.columns.tolist())

print("\nCLASS DISTRIBUTION:")
print(y.value_counts())

# Save preprocessed dataset
df.to_csv(
    r"C:\Electrical_Grid_Stability\preprocessed_data.csv",
    index=False
)

print("\nPreprocessed dataset saved successfully.")
