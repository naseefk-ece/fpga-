
import pandas as pd
import numpy as np
from pathlib import Path

base = Path(r"C:\Electrical_Grid_Stability")

df = pd.read_csv(
    base / "Results" / "fpga_verification.csv"
)

features = [
    "tau1", "tau2", "tau3", "tau4",
    "p1", "p2", "p3", "p4",
    "g1", "g2", "g3", "g4"
]

output = base / "Vitis_HLS" / "tb_random_forest.cpp"

with open(output, "w") as f:

    f.write('#include <iostream>\n')
    f.write('#include "random_forest.h"\n\n')

    f.write(f'#define NUM_TESTS {len(df)}\n\n')

    # Input test samples
    f.write(
        'static const float inputs[NUM_TESTS][12] = {\n'
    )

    for _, row in df.iterrows():

        values = [
            format(float(np.float32(row[c])), ".9e") + "f"
            for c in features
        ]

        f.write(
            "    {" + ", ".join(values) + "},\n"
        )

    f.write("};\n\n")

    # Expected Python predictions
    f.write(
        "static const int expected[NUM_TESTS] = {\n"
    )

    for prediction in df["Python_Prediction"]:

        f.write(f"    {int(prediction)},\n")

    f.write("};\n\n")

    # Actual dataset labels
    f.write(
        "static const int actual[NUM_TESTS] = {\n"
    )

    for label in df["Actual"]:

        f.write(f"    {int(label)},\n")

    f.write("};\n\n")

    # Main testbench
    f.write("""
int main()
{
    int matches = 0;
    int correct = 0;

    for (int i = 0; i < NUM_TESTS; i++)
    {
        int prediction = random_forest(
            inputs[i][0],
            inputs[i][1],
            inputs[i][2],
            inputs[i][3],
            inputs[i][4],
            inputs[i][5],
            inputs[i][6],
            inputs[i][7],
            inputs[i][8],
            inputs[i][9],
            inputs[i][10],
            inputs[i][11]
        );

        if (prediction == expected[i])
        {
            matches++;
        }
        else
        {
            std::cout << "Mismatch at sample "
                      << i << std::endl;
        }

        if (prediction == actual[i])
        {
            correct++;
        }
    }

    std::cout << "Total samples: "
              << NUM_TESTS << std::endl;

    std::cout << "Matching predictions: "
              << matches << std::endl;

    std::cout << "Mismatches: "
              << NUM_TESTS - matches << std::endl;

    std::cout << "Python-HLS agreement: "
              << 100.0 * matches / NUM_TESTS
              << "%" << std::endl;

    std::cout << "Classification accuracy: "
              << 100.0 * correct / NUM_TESTS
              << "%" << std::endl;

    if (matches == NUM_TESTS)
    {
        std::cout << "TEST PASSED" << std::endl;
        return 0;
    }

    std::cout << "TEST FAILED" << std::endl;
    return 1;
}
""")

print("Testbench generated successfully.")
print("Number of test samples:", len(df))
print("File location:", output)
