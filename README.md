# FPGA Design and Hardware Acceleration

## About This Repository

This repository showcases my hands-on projects and experiments in FPGA development, digital system design, hardware acceleration and embedded systems.

As an Electronics and Communication Engineering student, I am exploring how software algorithms can be implemented, integrated and optimized on dedicated hardware. My work focuses on hardware-software co-design using the Zynq-7000 processing system and programmable logic, High-Level Synthesis (HLS), and machine learning inference on FPGA.

This repository will be continuously updated with new FPGA projects as I develop my technical skills.

## Projects

| No. | Project | Technologies | Status |
|---|---|---|---|
| 01 | [FPGA-Based Linear Regression](./Iris_Linear_Regression) | Python, Vitis HLS, Vivado, Vitis, AXI4-Lite, PYNQ | Implemented; original floating-point board validation not yet verified |
| 02 | [FPGA-Based Electrical Grid Stability Classification](./Electrical_Grid_Stability) | Random Forest, Python, Vitis HLS, Vivado, AXI4-Lite, PYNQ | FPGA deployment verified |

## 01. FPGA-Based Linear Regression

Implementation of a multiple linear regression model using the Iris dataset on the Zynq-7000 FPGA architecture.

**Key highlights**

- Machine learning model training using Python.
- R² score of 0.9603, MSE of 0.1300 and RMSE of 0.3606 in Python evaluation.
- Hardware accelerator development using Vitis HLS.
- 37.5% reduction in estimated DSP resource utilization.
- PS–PL integration using AXI4-Lite.
- Successful hardware implementation and timing verification.
- Bare-metal embedded C application development.
- PYNQ Jupyter deployment files, including the bitstream, HWH metadata and notebook.

A separate fixed-point Iris implementation also produced a single-sample output on the PYNQ board. Numerical agreement with the original floating-point model has not been verified.

![Iris Vivado Block Design](./Iris_Linear_Regression/Results/Vivado_Block_Design.png)

[Explore the complete Iris Linear Regression project](./Iris_Linear_Regression)

## 02. FPGA-Based Electrical Grid Stability Classification

Implementation of a Random Forest classifier for predicting whether a simulated electrical grid operating scenario is stable or unstable. The model is trained in Python, converted into an HLS hardware accelerator, integrated using Vivado and deployed on the PYNQ-Z2 using Jupyter.

**Key highlights**

- 10,000 dataset records with 12 input features.
- 2,000 test samples used in FPGA verification.
- C simulation and C/RTL co-simulation passed.
- Optimized HLS design reduced latency from 202 to 134 cycles.
- All specified implementation timing constraints met.
- 88.35% FPGA classification accuracy; 100% Python–FPGA prediction agreement.
- Validated PS–PL communication and batch inference using PYNQ.

### HLS optimization

| Metric | Initial design | Optimized design | Reduction |
|---|---:|---:|---:|
| Latency (cycles) | 202 | 134 | 33.66% |
| BRAM_18K | 80 | 48 | 40.00% |
| DSP | 3 | 2 | 33.33% |
| FF | 3,300 | 2,286 | 30.73% |
| LUT | 3,909 | 2,805 | 28.24% |

### FPGA verification

| Metric | Result |
|---|---:|
| Classification accuracy | 88.35% |
| Software–hardware prediction agreement | 100% |
| Prediction mismatches (Python vs FPGA) | 0 |
| Average end-to-end inference call latency | 744.75 µs |
| Batch throughput | 1,290.77 samples/s |

100% Python–FPGA agreement confirms that the hardware reproduced the trained model's predictions; it does not mean 100% accuracy against the ground-truth labels. End-to-end latency includes Python and AXI communication overhead.

![Random Forest block design](./Electrical_Grid_Stability/Results/Vivado_Block_Design.webp)

![Random Forest FPGA accuracy](./Electrical_Grid_Stability/Results/accuracy_comparison.png)

[Explore the complete Electrical Grid Stability project](./Electrical_Grid_Stability)

## Development Platform

| Component | Specification |
|---|---|
| Board | PYNQ-Z2 |
| FPGA family | Zynq-7000 |
| Device | XC7Z020CLG400-1 |
| Processor | ARM Cortex-A9 |
| Vivado | 2022.2 |
| Vitis HLS | 2022.2 |
| Vitis IDE | 2022.2 |
| Languages | Verilog, C, C++, Python |
| Interfaces and environment | AXI4-Lite, PYNQ, Jupyter |

## Areas of Interest

- FPGA and RTL Design
- Digital System Design
- VLSI Design
- High-Level Synthesis
- Embedded Systems
- Hardware Acceleration
- Hardware–Software Co-Design
- Machine Learning on FPGA

## Repository Structure

```text
fpga-/
├── Iris_Linear_Regression/
│   ├── python/
│   ├── Vitis_HLS/
│   ├── Vivado/
│   ├── Vitis/
│   ├── Jupyter/
│   ├── Results/
│   └── README.md
├── Electrical_Grid_Stability/
│   ├── Dataset/
│   ├── Python/
│   ├── Vitis_HLS/
│   ├── Vivado/
│   ├── Jupyter/
│   ├── Results/
│   └── README.md
└── README.md
```

## Future Projects and Improvements

- Additional digital logic implementations
- Matrix multiplication accelerator documentation
- Digital signal processing on FPGA
- Fixed-point arithmetic and quantization
- Additional machine learning accelerators
- AXI-based peripherals
- Comparable CPU and FPGA performance benchmarking

## Author

**Naseef K**

Electronics and Communication Engineering  
TKM College of Engineering, Kollam, Kerala, India

[GitHub Profile](https://github.com/naseefk-ece)

---

An ongoing collection of FPGA projects, practical experiments and learning experiences.
