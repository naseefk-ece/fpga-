import pandas as pd
from sklearn.datasets import load_iris

# Load original Iris dataset
iris = load_iris()

# Convert dataset into a DataFrame
df = pd.DataFrame(
    iris.data,
    columns=iris.feature_names
)

# Display first 10 samples
print("Original Iris Dataset:")
print(df.head(10))

# Display dataset dimensions
print("\nDataset shape:", df.shape)

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Save dataset as CSV
df.to_csv("iris_dataset.csv", index=False)

print("\nCSV file created successfully!")