
import json
import numpy as np
import pandas as pd

from pathlib import Path

# 1. Project directories
base = Path(r"C:\Electrical_Grid_Stability")
hls = base / "Vitis_HLS"
results = base / "Results"

# 2. Load extracted model parameters
with open(hls / "forest_parameters.json", "r") as file:
    model = json.load(file)

trees = model["trees"]
features = model["feature_names"]

n_trees = model["n_trees"]
max_depth = model["max_depth"]
total_nodes = model["total_nodes"]

print("Number of trees:", n_trees)
print("Maximum depth:", max_depth)
print("Total nodes:", total_nodes)

# 3. Flatten all decision trees
tree_offsets = []
feature_array = []
threshold_array = []
left_array = []
right_array = []
probability_array = []

offset = 0

for tree in trees:

    tree_offsets.append(offset)

    for i in range(tree["node_count"]):

        feature_array.append(tree["feature"][i])

        # Preserve original threshold precision
        threshold_array.append(tree["threshold"][i])

        left = tree["children_left"][i]
        right = tree["children_right"][i]

        left_array.append(
            left + offset if left != -1 else -1
        )

        right_array.append(
            right + offset if right != -1 else -1
        )

        probability_array.append(
            tree["probability_unstable"][i]
        )

    offset += tree["node_count"]

# 4. Manual Random Forest inference
def predict_sample(x):

    probability_sum = 0.0

    for t in range(n_trees):

        node = tree_offsets[t]

        while left_array[node] != -1:

            feature = feature_array[node]
            threshold = threshold_array[node]

            if float(x[feature]) <= threshold:
                node = left_array[node]
            else:
                node = right_array[node]

        probability_sum += probability_array[node]

    probability = probability_sum / n_trees

    prediction = int(probability > 0.5)

    return prediction, probability

# 5. Load FPGA verification dataset
df = pd.read_csv(
    results / "fpga_verification.csv"
)

X = df[features].to_numpy(dtype=np.float32)

expected = df["Python_Prediction"].to_numpy()

predictions = []
probabilities = []

for sample in X:

    prediction, probability = predict_sample(sample)

    predictions.append(prediction)
    probabilities.append(probability)

predictions = np.array(predictions)
probabilities = np.array(probabilities)

# 6. Compare manual inference with sklearn
matches = np.sum(predictions == expected)
mismatches = len(expected) - matches

agreement = matches / len(expected) * 100

probability_error = np.max(
    np.abs(
        probabilities -
        df["Probability_Unstable"].to_numpy()
    )
)

print("\nINFERENCE VERIFICATION")
print("Total samples:", len(expected))
print("Matching predictions:", matches)
print("Mismatching predictions:", mismatches)
print("Agreement (%):", agreement)
print("Maximum probability error:", probability_error)

# Stop if inference verification fails
if mismatches != 0:
    raise RuntimeError("Inference verification failed.")

# 7. Function to write C++ arrays
def write_array(file, dtype, name, values):

    file.write(
        f"static const {dtype} {name}[{len(values)}] = {{\n"
    )

    for i, value in enumerate(values):

        if dtype == "double":
            text = format(float(value), ".17e")
        else:
            text = str(int(value))

        file.write(text)

        if i < len(values) - 1:
            file.write(", ")

        if (i + 1) % 8 == 0:
            file.write("\n")

    file.write("\n};\n\n")

# 8. Generate C++ header file
header_path = hls / "forest_model.h"

with open(header_path, "w") as file:

    file.write("#ifndef FOREST_MODEL_H\n")
    file.write("#define FOREST_MODEL_H\n\n")

    file.write(f"#define NUM_FEATURES {len(features)}\n")
    file.write(f"#define NUM_TREES {n_trees}\n")
    file.write(f"#define MAX_DEPTH {max_depth}\n")
    file.write(f"#define TOTAL_NODES {total_nodes}\n\n")

    write_array(
        file, "int", "TREE_OFFSETS", tree_offsets
    )

    write_array(
        file, "int", "FEATURE", feature_array
    )

    write_array(
        file, "double", "THRESHOLD", threshold_array
    )

    write_array(
        file, "int", "LEFT_CHILD", left_array
    )

    write_array(
        file, "int", "RIGHT_CHILD", right_array
    )

    write_array(
        file, "double", "PROBABILITY", probability_array
    )

    file.write("#endif\n")

# 9. Save verification results
df["Manual_Prediction"] = predictions
df["Manual_Probability"] = probabilities

df.to_csv(
    results / "inference_verification.csv",
    index=False
)

print("\nHeader file generated successfully.")
print("Header location:", header_path)
