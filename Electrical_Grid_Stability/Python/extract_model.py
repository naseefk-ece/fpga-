
import pandas as pd
import numpy as np
import joblib
import json

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Project directory
base = Path(r"C:\Electrical_Grid_Stability")
results = base / "Results"

# Create HLS folder
hls = base / "Vitis_HLS"
hls.mkdir(exist_ok=True)

# 1. Load optimization results
comparison = pd.read_csv(
    results / "model_comparison.csv"
)

best_accuracy = comparison["Accuracy"].max()

# Select models within 1 percentage point
# of the best cross-validation accuracy
candidates = comparison[
    comparison["Accuracy"] >= best_accuracy - 0.01
]

selected = candidates.sort_values(
    ["Nodes", "Recall", "Accuracy"],
    ascending=[True, False, False]
).iloc[0]

n_trees = int(selected["Trees"])
max_depth = int(selected["Depth"])

print("\nSELECTED MODEL:")
print(selected)

# 2. Load preprocessed dataset
df = pd.read_csv(base / "preprocessed_data.csv")

features = [
    "tau1", "tau2", "tau3", "tau4",
    "p1", "p2", "p3", "p4",
    "g1", "g2", "g3", "g4"
]

X = df[features]
y = df["stabf"]

# 3. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 4. Train final model
model = RandomForestClassifier(
    n_estimators=n_trees,
    max_depth=max_depth,
    criterion="gini",
    max_features="sqrt",
    bootstrap=True,
    random_state=42
)

model.fit(X_train, y_train)

# 5. Evaluate final model
y_pred = model.predict(X_test)

print("\nFINAL MODEL ACCURACY:")
print(accuracy_score(y_test, y_pred))

print("\nCLASSIFICATION REPORT:")
print(classification_report(
    y_test,
    y_pred,
    target_names=["Stable", "Unstable"]
))

print("\nCONFUSION MATRIX:")
print(confusion_matrix(y_test, y_pred))

# 6. Save final trained model
joblib.dump(
    model,
    base / "final_random_forest.pkl"
)

# 7. Extract tree parameters
forest = []
total_nodes = 0

for i, estimator in enumerate(model.estimators_):

    tree = estimator.tree_

    # Extract class probabilities
    values = tree.value[:, 0, :]

    probabilities = (
        values / values.sum(axis=1, keepdims=True)
    )

    unstable_index = list(model.classes_).index(1)

    tree_data = {
        "tree_id": i,
        "node_count": int(tree.node_count),
        "max_depth": int(tree.max_depth),
        "feature": tree.feature.tolist(),
        "threshold": tree.threshold.tolist(),
        "children_left": tree.children_left.tolist(),
        "children_right": tree.children_right.tolist(),
        "probability_unstable":
            probabilities[:, unstable_index].tolist()
    }

    forest.append(tree_data)

    total_nodes += tree.node_count

    print(
        f"Tree {i+1}: "
        f"Nodes={tree.node_count}, "
        f"Depth={tree.max_depth}"
    )

# 8. Create complete model structure
model_data = {
    "n_features": len(features),
    "feature_names": features,
    "n_trees": n_trees,
    "max_depth": max_depth,
    "total_nodes": int(total_nodes),
    "trees": forest
}

# 9. Save extracted parameters
with open(
    hls / "forest_parameters.json",
    "w"
) as file:

    json.dump(model_data, file, indent=4)

# 10. Save FPGA verification dataset
verification = X_test.copy()

verification["Actual"] = y_test
verification["Python_Prediction"] = y_pred

verification["Probability_Unstable"] = (
    model.predict_proba(X_test)[:, unstable_index]
)

verification.to_csv(
    results / "fpga_verification.csv",
    index=False
)

print("\nTOTAL TREES:", n_trees)
print("MAXIMUM DEPTH:", max_depth)
print("TOTAL NODES:", total_nodes)

print("\nModel extraction completed successfully.")
print("Parameters saved in:", hls)
