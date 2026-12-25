// ==============================================================
// Vitis HLS - High-Level Synthesis from C, C++ and OpenCL v2022.2 (64-bit)
// Tool Version Limit: 2019.12
// Copyright 1986-2022 Xilinx, Inc. All Rights Reserved.
// ==============================================================
/***************************** Include Files *********************************/
#include "xiris_linear_regression.h"

/************************** Function Implementation *************************/
#ifndef __linux__
int XIris_linear_regression_CfgInitialize(XIris_linear_regression *InstancePtr, XIris_linear_regression_Config *ConfigPtr) {
    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(ConfigPtr != NULL);

    InstancePtr->Ctrl_BaseAddress = ConfigPtr->Ctrl_BaseAddress;
    InstancePtr->IsReady = XIL_COMPONENT_IS_READY;

    return XST_SUCCESS;
}
#endif

void XIris_linear_regression_Start(XIris_linear_regression *InstancePtr) {
    u32 Data;

    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XIris_linear_regression_ReadReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_AP_CTRL) & 0x80;
    XIris_linear_regression_WriteReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_AP_CTRL, Data | 0x01);
}

u32 XIris_linear_regression_IsDone(XIris_linear_regression *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XIris_linear_regression_ReadReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_AP_CTRL);
    return (Data >> 1) & 0x1;
}

u32 XIris_linear_regression_IsIdle(XIris_linear_regression *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XIris_linear_regression_ReadReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_AP_CTRL);
    return (Data >> 2) & 0x1;
}

u32 XIris_linear_regression_IsReady(XIris_linear_regression *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XIris_linear_regression_ReadReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_AP_CTRL);
    // check ap_start to see if the pcore is ready for next input
    return !(Data & 0x1);
}

void XIris_linear_regression_EnableAutoRestart(XIris_linear_regression *InstancePtr) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XIris_linear_regression_WriteReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_AP_CTRL, 0x80);
}

void XIris_linear_regression_DisableAutoRestart(XIris_linear_regression *InstancePtr) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XIris_linear_regression_WriteReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_AP_CTRL, 0);
}

u32 XIris_linear_regression_Get_return(XIris_linear_regression *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XIris_linear_regression_ReadReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_AP_RETURN);
    return Data;
}
void XIris_linear_regression_Set_x1(XIris_linear_regression *InstancePtr, u32 Data) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XIris_linear_regression_WriteReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_X1_DATA, Data);
}

u32 XIris_linear_regression_Get_x1(XIris_linear_regression *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XIris_linear_regression_ReadReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_X1_DATA);
    return Data;
}

void XIris_linear_regression_Set_x2(XIris_linear_regression *InstancePtr, u32 Data) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XIris_linear_regression_WriteReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_X2_DATA, Data);
}

u32 XIris_linear_regression_Get_x2(XIris_linear_regression *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XIris_linear_regression_ReadReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_X2_DATA);
    return Data;
}

void XIris_linear_regression_Set_x3(XIris_linear_regression *InstancePtr, u32 Data) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XIris_linear_regression_WriteReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_X3_DATA, Data);
}

u32 XIris_linear_regression_Get_x3(XIris_linear_regression *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XIris_linear_regression_ReadReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_X3_DATA);
    return Data;
}

void XIris_linear_regression_InterruptGlobalEnable(XIris_linear_regression *InstancePtr) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XIris_linear_regression_WriteReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_GIE, 1);
}

void XIris_linear_regression_InterruptGlobalDisable(XIris_linear_regression *InstancePtr) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XIris_linear_regression_WriteReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_GIE, 0);
}

void XIris_linear_regression_InterruptEnable(XIris_linear_regression *InstancePtr, u32 Mask) {
    u32 Register;

    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Register =  XIris_linear_regression_ReadReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_IER);
    XIris_linear_regression_WriteReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_IER, Register | Mask);
}

void XIris_linear_regression_InterruptDisable(XIris_linear_regression *InstancePtr, u32 Mask) {
    u32 Register;

    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Register =  XIris_linear_regression_ReadReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_IER);
    XIris_linear_regression_WriteReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_IER, Register & (~Mask));
}

void XIris_linear_regression_InterruptClear(XIris_linear_regression *InstancePtr, u32 Mask) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XIris_linear_regression_WriteReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_ISR, Mask);
}

u32 XIris_linear_regression_InterruptGetEnabled(XIris_linear_regression *InstancePtr) {
    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    return XIris_linear_regression_ReadReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_IER);
}

u32 XIris_linear_regression_InterruptGetStatus(XIris_linear_regression *InstancePtr) {
    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    return XIris_linear_regression_ReadReg(InstancePtr->Ctrl_BaseAddress, XIRIS_LINEAR_REGRESSION_CTRL_ADDR_ISR);
}

