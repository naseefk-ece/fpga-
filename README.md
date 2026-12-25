# FPGA Design and Hardware Acceleration

## About This Repository

This repository showcases my hands-on projects and experiments in FPGA development, digital system design, hardware acceleration and embedded systems.

As an Electronics and Communication Engineering student, I am exploring how software algorithms can be implemented, integrated and optimized on dedicated hardware.

This repository will be continuously updated with new FPGA projects as I develop my technical skills.

## Projects

| No. | Project | Technologies | Status |
|---|---|---|---|
| 01 | [FPGA-Based Linear Regression](./Iris_Linear_Regression) | Python, Vitis HLS, Vivado, AXI4-Lite | Hardware validation pending |

### 01. FPGA-Based Linear Regression

Implementation of a multiple linear regression model using the Iris dataset on the Zynq-7000 FPGA architecture.

**Key highlights:**

- Machine learning model training using Python.
- R² score of 0.9603.
- Hardware accelerator development using Vitis HLS.
- 37.5% reduction in estimated DSP resource utilization.
- PS–PL integration using AXI4-Lite.
- Successful hardware implementation and timing verification.
- Bare-metal embedded C application development.

![Block Design](./Iris_Linear_Regression/Results/Vivado_Block_Design.png)

[Explore the complete project](./Iris_Linear_Regression)

## Development Platform

| Component | Specification |
|---|---|
| FPGA | Zynq-7000 |
| Device | XC7Z020CLG400-1 |
| Processor | ARM Cortex-A9 |
| Vivado | 2022.2 |
| Vitis HLS | 2022.2 |
| Vitis IDE | 2022.2 |
| Languages | Verilog, C, C++, Python |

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
│   ├── Results/
│   └── README.md
└── README.md
```

## Future Projects

- Digital logic implementations
- Matrix multiplication accelerator
- Digital signal processing on FPGA
- Fixed-point arithmetic
- Machine learning accelerators
- AXI-based peripherals

## Author

**Naseef K**

Electronics and Communication Engineering  
TKM College of Engineering, Kollam, Kerala, India

[GitHub Profile](https://github.com/naseefk-ece)

---

An ongoing collection of FPGA projects, practical experiments and learning experiences.
