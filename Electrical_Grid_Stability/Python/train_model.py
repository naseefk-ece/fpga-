
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# 1. Project directory
base = Path(r"C:\Electrical_Grid_Stability")

results = base / "Results"
results.mkdir(exist_ok=True)

# 2. Load preprocessed dataset
df = pd.read_csv(base / "preprocessed_data.csv")

# 3. Separate input features and target
X = df.drop(columns=["stabf"])
y = df["stabf"]

# 4. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))

# 5. Create Random Forest model
model = RandomForestClassifier(
    n_estimators=10,
    max_depth=5,
    criterion="gini",
    max_features="sqrt",
    bootstrap=True,
    random_state=42
)

# 6. Train model
model.fit(X_train, y_train)

print("\nModel training completed.")

# 7. Predict test samples
y_pred = model.predict(X_test)

# 8. Performance evaluation
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

print("\nMODEL PERFORMANCE")
print("Accuracy :", accuracy)
print("Precision:", precision)
print("Recall   :", recall)
print("F1 Score :", f1)

print("\nTraining Accuracy:",
      model.score(X_train, y_train))

print("\nCLASSIFICATION REPORT:")
print(classification_report(
    y_test,
    y_pred,
    target_names=["Stable", "Unstable"]
))

# 9. Confusion matrix
cm = confusion_matrix(y_test, y_pred)

print("\nCONFUSION MATRIX:")
print(cm)

# 10. Model complexity
print("\nMODEL COMPLEXITY:")

total_nodes = 0

for i, tree in enumerate(model.estimators_):
    nodes = tree.tree_.node_count
    depth = tree.tree_.max_depth

    total_nodes += nodes

    print(f"Tree {i+1}: Nodes={nodes}, Depth={depth}")

print("Total nodes:", total_nodes)

# 11. Save trained model
joblib.dump(model, base / "random_forest_model.pkl")

# 12. Save test predictions
predictions = X_test.copy()
predictions["Actual"] = y_test
predictions["Predicted"] = y_pred

predictions.to_csv(
    results / "prediction_results.csv",
    index=False
)

# 13. Save test dataset for FPGA verification
test_data = X_test.copy()
test_data["Actual"] = y_test

test_data.to_csv(
    results / "test_data.csv",
    index=False
)

# 14. Plot confusion matrix
plt.figure(figsize=(7, 5))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Stable", "Unstable"],
    yticklabels=["Stable", "Unstable"]
)

plt.xlabel("Predicted Class")
plt.ylabel("Actual Class")
plt.title("Random Forest Confusion Matrix")
plt.tight_layout()

plt.savefig(
    results / "confusion_matrix.png",
    dpi=300
)

plt.show()

# 15. Feature importance
importance = pd.Series(
    model.feature_importances_,
    index=X.columns
).sort_values(ascending=False)

print("\nFEATURE IMPORTANCE:")
print(importance)

plt.figure(figsize=(10, 6))

importance.sort_values().plot(
    kind="barh",
    color="steelblue"
)

plt.xlabel("Importance")
plt.ylabel("Features")
plt.title("Random Forest Feature Importance")
plt.tight_layout()

plt.savefig(
    results / "feature_importance.png",
    dpi=300
)

plt.show()

print("\nModel and results saved successfully.")
