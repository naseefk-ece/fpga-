
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path
from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    cross_validate
)
from sklearn.ensemble import RandomForestClassifier

# Project directory
base = Path(r"C:\Electrical_Grid_Stability")

results = base / "Results"
results.mkdir(exist_ok=True)

# Load dataset
df = pd.read_csv(base / "preprocessed_data.csv")

X = df.drop(columns=["stabf"])
y = df["stabf"]

# Preserve original test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Different model configurations
tree_options = [5, 10, 20, 30]
depth_options = [3, 5, 7]

records = []

# Cross-validation
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

for trees in tree_options:

    for depth in depth_options:

        model = RandomForestClassifier(
            n_estimators=trees,
            max_depth=depth,
            criterion="gini",
            max_features="sqrt",
            bootstrap=True,
            random_state=42
        )

        scores = cross_validate(
            model,
            X_train,
            y_train,
            cv=cv,
            scoring=[
                "accuracy",
                "precision",
                "recall",
                "f1"
            ]
        )

        # Train on full training dataset
        model.fit(X_train, y_train)

        # Count actual decision tree nodes
        nodes = sum(
            tree.tree_.node_count
            for tree in model.estimators_
        )

        records.append({
            "Trees": trees,
            "Depth": depth,
            "Nodes": nodes,
            "Accuracy": scores["test_accuracy"].mean(),
            "Precision": scores["test_precision"].mean(),
            "Recall": scores["test_recall"].mean(),
            "F1": scores["test_f1"].mean()
        })

        print(
            f"Trees={trees}, "
            f"Depth={depth}, "
            f"Nodes={nodes}, "
            f"Accuracy={scores['test_accuracy'].mean():.4f}"
        )

# Convert results into DataFrame
comparison = pd.DataFrame(records)

print("\nMODEL COMPARISON:")
print(comparison.round(4).to_string(index=False))

# Save comparison results
comparison.to_csv(
    results / "model_comparison.csv",
    index=False
)

# Plot accuracy vs complexity
plt.figure(figsize=(10, 6))

for trees in tree_options:

    subset = comparison[
        comparison["Trees"] == trees
    ].sort_values("Nodes")

    plt.plot(
        subset["Nodes"],
        subset["Accuracy"] * 100,
        marker="o",
        label=f"{trees} Trees"
    )

plt.xlabel("Total Decision Tree Nodes")
plt.ylabel("Cross-validation Accuracy (%)")
plt.title("Random Forest Accuracy vs Complexity")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(
    results / "accuracy_vs_complexity.png",
    dpi=300
)

plt.show()

print("\nOptimization study completed.")
