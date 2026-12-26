
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project directory
base = Path(r"C:\Electrical_Grid_Stability")

# Load preprocessed dataset
df = pd.read_csv(base / "preprocessed_data.csv")

# Create Results folder
results = base / "Results"
results.mkdir(exist_ok=True)

# Separate input features
X = df.drop(columns=["stabf"])

# 1. Class distribution
plt.figure(figsize=(7, 5))

sns.countplot(data=df, x="stabf")

plt.xticks([0, 1], ["Stable", "Unstable"])
plt.title("Grid Stability Class Distribution")
plt.xlabel("Grid Condition")
plt.ylabel("Number of Samples")
plt.tight_layout()

plt.savefig(results / "class_distribution.png", dpi=300)
plt.show()

# 2. Feature distributions
X.hist(figsize=(14, 10), bins=30)

plt.suptitle("Input Feature Distributions")
plt.tight_layout()

plt.savefig(results / "feature_distributions.png", dpi=300)
plt.show()

# 3. Correlation heatmap
plt.figure(figsize=(13, 10))

sns.heatmap(
    df.corr(),
    annot=True,
    fmt=".2f",
    cmap="coolwarm"
)

plt.title("Feature Correlation Matrix")
plt.tight_layout()

plt.savefig(results / "correlation_matrix.png", dpi=300)
plt.show()

# 4. Box plots
fig, axes = plt.subplots(3, 4, figsize=(16, 12))

for i, feature in enumerate(X.columns):

    ax = axes.flatten()[i]

    sns.boxplot(
        data=df,
        x="stabf",
        y=feature,
        ax=ax
    )

    ax.set_xticks([0, 1])
    ax.set_xticklabels(["Stable", "Unstable"])
    ax.set_title(feature)
    ax.set_xlabel("")

plt.suptitle("Stable vs Unstable Feature Comparison")
plt.tight_layout()

plt.savefig(results / "boxplots.png", dpi=300)
plt.show()

print("\nAll graphs generated successfully.")
print("Results saved in:", results)
