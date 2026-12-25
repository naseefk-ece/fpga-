
# FPGA-Based Linear Regression on Zynq-7000

## Overview

This project explores the implementation of a machine learning regression model on a Zynq-7000 FPGA using hardware–software co-design.

The Iris dataset is used to train a multiple linear regression model in Python. The trained model is then implemented as a hardware accelerator using Vitis HLS and integrated with the ARM Cortex-A9 Processing System using Vivado.

The main objective of this project is to understand how a machine learning algorithm can be transferred from a software environment to dedicated FPGA hardware.

## Project Objectives

- Train a multiple linear regression model using Python.
- Implement machine learning inference using C++ in Vitis HLS.
- Optimize FPGA hardware resource utilization.
- Develop a custom AXI4-Lite IP core.
- Integrate the Processing System (PS) and Programmable Logic (PL).
- Develop an embedded C application to communicate with the hardware accelerator.

## Hardware and Software

| Component | Specification |
|---|---|
| FPGA | Zynq-7000 |
| Device | XC7Z020CLG400-1 |
| Processor | ARM Cortex-A9 |
| Hardware design | Vivado 2022.2 |
| High-Level Synthesis | Vitis HLS 2022.2 |
| Embedded software | Vitis IDE 2022.2 |
| Model training | Python |
| ML library | Scikit-learn |
| Dataset | Iris |
| Communication | AXI4-Lite |
| Data type | 32-bit floating point |

## System Architecture

```text
             Iris Dataset
                  |
                  v
          Python ML Training
                  |
                  v
       Trained Model Coefficients
                  |
                  v
             Vitis HLS
                  |
                  v
          Custom Regression IP
                  |
                  v
        Vivado Hardware Design
                  |
        +---------+---------+
        |                   |
        v                   v
  Processing System   Programmable Logic
   ARM Cortex-A9       Regression IP
        |                   |
        +---- AXI4-Lite ----+
        |
        v
   Prediction Output
```

The Processing System supplies the input features to the hardware accelerator through AXI4-Lite registers. The Programmable Logic performs the regression calculation and returns the predicted value to the processor.

## Dataset and Machine Learning Model

The Iris dataset contains 150 samples with four numerical flower measurements.

Instead of performing the usual Iris flower classification, this project uses the dataset for a regression task.

### Input Features

- Sepal length (x1)
- Sepal width (x2)
- Petal width (x3)

### Target Variable

- Petal length (y)

All measurements are expressed in centimetres.

### Mathematical Model

The multiple linear regression equation is:

$$
y = w_1x_1+w_2x_2+w_3x_3+b
$$

The trained coefficients are:

| Parameter | Value |
|---|---:|
| Weight 1 | 0.7228146259 |
| Weight 2 | -0.6358164940 |
| Weight 3 | 1.4675240315 |
| Bias | -0.2621959026 |

Therefore, the implemented regression model is approximately:

$$
y=0.722815x_1-0.635816x_2+1.467524x_3-0.262196
$$

## Python Model Performance

The model was trained and evaluated using Python and Scikit-learn.

| Evaluation Metric | Result |
|---|---:|
| R² Score | 0.960329 |
| Mean Squared Error (MSE) | 0.130016 |
| Root Mean Squared Error (RMSE) | 0.360578 |

The R² score indicates that the model explains approximately 96.03% of the variance in the target values of the evaluated dataset.

![Python Model Performance](Results/Python_Model_Performance.png)

## Vitis HLS Implementation

The trained regression equation was implemented in C++ using Vitis HLS.

The top-level function is:

```cpp
float Iris_Linear_Regression(float x1, float x2, float x3);
```

AXI4-Lite interfaces were used to enable communication between the hardware accelerator and the ARM processor.

The implementation performs floating-point multiplication and addition using the trained model coefficients.

### C Simulation

The functionality of the accelerator was verified using a C++ testbench.

| Parameter | Value |
|---|---:|
| Sepal length | 5.1 cm |
| Sepal width | 3.5 cm |
| Petal width | 0.2 cm |
| Actual petal length | 1.4 cm |
| Predicted petal length | 1.49231 cm |
| Simulation status | PASSED |

![HLS C Simulation](Results/HLS_C_Simulation.png)

### Hardware Optimization

Two HLS synthesis configurations were evaluated to understand the trade-off between resource utilization and computational latency.

The optimized implementation uses an allocation directive to limit floating-point multiplication resources and encourage hardware resource sharing.

| Parameter | Initial Design | Optimized Design |
|---|---:|---:|
| Latency (clock cycles) | 18 | 19 |
| DSP | 8 | 5 |
| Flip-Flops | 820 | 710 |
| LUTs | 1490 | 1187 |

### Resource Reduction

- DSP utilization reduced by 37.50%.
- Flip-flop utilization reduced by 13.41%.
- LUT utilization reduced by 20.34%.
- Latency increased by only one clock cycle.

The optimized design demonstrates how resource sharing can reduce hardware requirements at the cost of a small increase in latency.

### Initial Synthesis

![Initial HLS Synthesis](Results/HLS_Initial_Synthesis.png)

### Optimized Synthesis

![Optimized HLS Synthesis](Results/HLS_Optimized_Synthesis.png)

## Vivado Hardware Integration

The optimized HLS design was exported as a custom IP core and integrated with the Zynq Processing System using Vivado
