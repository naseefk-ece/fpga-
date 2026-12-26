# FPGA-Based Electrical Grid Stability Classification

A Random Forest machine-learning classifier implemented as a hardware accelerator on the **PYNQ-Z2 (XC7Z020CLG400-1)** Zynq-7000 platform. Model training and parameter extraction are performed in Python, while inference is executed in programmable logic (PL). The ARM processing system (PS) communicates with the accelerator through AXI4-Lite using a PYNQ Jupyter notebook.

## Project overview

The goal is to classify an operating scenario of a simulated electrical grid as stable or unstable and study the latency and hardware resource utilization of FPGA inference.

- Train a Random Forest classifier on the Electrical Grid Stability dataset.
- Extract its decision-tree parameters and implement inference in synthesizable C++.
- Verify the accelerator using C simulation and C/RTL co-simulation.
- Optimize the HLS design and integrate the exported IP in Vivado.
- Run and evaluate the deployed accelerator from Jupyter on the PYNQ-Z2.

## Dataset

Source: [UCI Electrical Grid Stability Simulated Data](https://archive.ics.uci.edu/dataset/471/electrical+grid+stability+simulated+data).

| Item | Value |
|---|---:|
| Total samples | 10,000 |
| Training samples | 8,000 |
| Test samples | 2,000 |
| Numerical input features | 12 |
| Classes | Stable, unstable |
| Stable records | 3,620 |
| Unstable records | 6,380 |

The input features are `tau1`–`tau4` (reaction times), `p1`–`p4` (nominal power), and `g1`–`g4` (elasticity coefficients). The label is `stabf`: stable = 0, unstable = 1. The numerical stability indicator `stab` is excluded from the predictors to avoid target leakage.

## Hardware and software

| Component | Specification |
|---|---|
| FPGA platform | PYNQ-Z2 |
| Target FPGA | XC7Z020CLG400-1 |
| Tools | Vitis HLS 2022.2, Vivado 2022.2 |
| Software | Python, NumPy, Pandas, scikit-learn, Matplotlib, PYNQ/Jupyter |
| HLS top function | `random_forest` |
| HLS clock target | 10 ns (100 MHz) |
| PS–PL interface | AXI4-Lite |

## System architecture

```mermaid
flowchart LR
    A[UCI dataset] --> B[Python Random Forest training]
    B --> C[Tree parameters]
    C --> D[Vitis HLS inference IP]
    D --> E[Vivado Zynq PS-PL integration]
    E --> F[BIT and HWH files]
    F --> G[PYNQ overlay]
    H[Jupyter: verification CSV] --> I[ARM PS]
    I <-->|AXI4-Lite| J[Random Forest accelerator in PL]
    G --> J
    I --> K[Classification and performance results]
```

![Vivado block design](Results/Vivado_Block_Design.webp)

## Repository structure

```text
Electrical_Grid_Stability/
├── Dataset/
│   ├── Data_for_UCI_named.csv
│   └── preprocessed_data.csv
├── Python/
│   ├── dataset_analysis.py
│   ├── data_visualization.py
│   ├── preprocessing.py
│   ├── train_model.py
│   ├── model_optimization.py
│   ├── extract_model.py
│   ├── generate_hls_header.py
│   ├── generate_testbench.py
│   └── final_random_forest.pkl
├── Vitis_HLS/
│   ├── random_forest.cpp
│   ├── random_forest.h
│   ├── forest_model.h
│   ├── forest_parameters.json
│   └── tb_random_forest.cpp
├── Vivado/
│   ├── design_1.bd
│   ├── grid_design.tcl
│   └── export.zip
├── Jupyter/
│   ├── grid_stability.bit
│   ├── grid_stability.hwh
│   ├── grid_stability.ipynb
│   ├── grid_stability_results.html
│   └── fpga_verification.csv
├── Results/
└── README.md
```

## Setup and usage

### 1. Python model development

Install dependencies in the Python environment used for training:

```cmd
py -m pip install numpy pandas scikit-learn matplotlib seaborn joblib
```

Open the Python scripts and update any hard-coded Windows paths to match your local clone. The scripts were originally developed under `C:\Electrical_Grid_Stability`; their path configuration has not been independently verified as portable. Run the dataset analysis, visualization, preprocessing, model training, optimization, model extraction and HLS-generation scripts in that order, for example:

```cmd
cd Python
py dataset_analysis.py
py data_visualization.py
py preprocessing.py
py train_model.py
py model_optimization.py
py extract_model.py
py generate_hls_header.py
py generate_testbench.py
```

The trained model and generated HLS parameters are included so that the deployment can also be examined without retraining. Load serialized models only from trusted sources.

### 2. HLS accelerator

In Vitis HLS 2022.2, create a Vivado IP flow project with top function `random_forest`, target part `xc7z020clg400-1` and a 10 ns clock target. Add the C++ source and required headers from `Vitis_HLS`, then add `tb_random_forest.cpp` as the testbench. Run C simulation, C synthesis, C/RTL co-simulation and export RTL as Vivado IP. The selected optimized design is solution2; the provided exported IP can also be reused.

### 3. Vivado integration

Unzip `Vivado/export.zip` into an IP repository directory and register it with Vivado. Create a project for the matching device or board. Source `Vivado/grid_design.tcl` (adjust any IP repository paths), or inspect the supplied block design. Verify the board-specific PS configuration, AXI interconnect, clock and reset, then generate the HDL wrapper, synthesis, implementation, and bitstream. Export the matching HWH hardware metadata.

### 4. PYNQ Jupyter deployment

Copy the following four files from `Jupyter/` to the same directory on a configured PYNQ-Z2 board:

- `grid_stability.bit`
- `grid_stability.hwh`
- `fpga_verification.csv`
- `grid_stability.ipynb`

Open the notebook and run it using the board's Python environment. The notebook loads the overlay, writes 12 IEEE-754 float values through AXI4-Lite, starts the accelerator, waits for completion and reads the class prediction. It compares FPGA results with Python predictions and reference labels, generates figures and saves CSV results under a local `Results/` directory.

The HTML file and notebook's saved outputs document the recorded run. The notebook was reconstructed from the original HTML export; its Python code was preserved and syntactically checked, but the reconstructed file has not been rerun on the board.

## Verification and HLS optimization

C simulation: **2,000/2,000 software-reference predictions matched; TEST PASSED.** C/RTL co-simulation for solution2 also passed.

| HLS metric | Solution1 | Solution2 | Reduction |
|---|---:|---:|---:|
| Latency (cycles) | 202 | 134 | 33.66% |
| Latency at target clock (µs) | 2.020 | 1.340 | 33.66% |
| BRAM_18K | 80 | 48 | 40.00% |
| DSP | 3 | 2 | 33.33% |
| FF | 3,300 | 2,286 | 30.73% |
| LUT | 3,909 | 2,805 | 28.24% |

![HLS comparison](Results/HLS_Solution_Comparison.webp)

## Vivado implementation

| Resource | Used | Available | Utilization |
|---|---:|---:|---:|
| LUT | 1,844 | 53,200 | 3.47% |
| LUTRAM | 86 | 17,400 | 0.49% |
| FF | 2,325 | 106,400 | 2.19% |
| BRAM tiles | 23 | 140 | 16.43% |
| DSP | 2 | 220 | 0.91% |

Setup slack: +1.636 ns; hold slack: +0.041 ns. All specified timing constraints were met. Vivado estimated total on-chip power at 1.738 W (not measured physical board power). HLS BRAM_18K units and implemented BRAM tile units are distinct.

## FPGA classification results

| Metric | Recorded result |
|---|---:|
| Test samples | 2,000 |
| Python accuracy | 88.35% |
| FPGA accuracy | 88.35% |
| Python–FPGA prediction agreement | 100% |
| Python–FPGA mismatches | 0 |
| Precision (unstable) | 87.28% |
| Recall (unstable) | 95.69% |
| F1-score (unstable) | 91.29% |
| Total batch time | 1.549460 s |
| Average inference call latency | 744.7511 µs |
| Throughput | 1,290.77 samples/s |

![Accuracy comparison](Results/accuracy_comparison.png)

![Confusion matrix](Results/confusion_matrix.png)

![Inference latency](Results/inference_latency.png)

The 100% agreement means that FPGA inference matched the software model, not that every classification matched its ground truth. The Jupyter timing includes Python and AXI communication overhead and is distinct from the HLS core latency. No comparable CPU benchmark was recorded, so no CPU-to-FPGA speedup is claimed.

## Future improvements

- Explore fixed-point quantization of tree parameters.
- Evaluate accuracy and resource trade-offs for different forest configurations.
- Perform comparable software and hardware inference benchmarks.
- Verify portability of the training and design-generation scripts.

This is an educational implementation using simulated grid data, not a validated real-world grid protection system.

## Author

**Naseef K.**  
B.Tech Electronics and Communication Engineering  
TKM College of Engineering, Kollam
