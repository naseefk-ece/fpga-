// ==============================================================
// Vitis HLS - High-Level Synthesis from C, C++ and OpenCL v2022.2 (64-bit)
// Tool Version Limit: 2019.12
// Copyright 1986-2022 Xilinx, Inc. All Rights Reserved.
// ==============================================================
#ifndef __linux__

#include "xstatus.h"
#include "xparameters.h"
#include "xiris_linear_regression.h"

extern XIris_linear_regression_Config XIris_linear_regression_ConfigTable[];

XIris_linear_regression_Config *XIris_linear_regression_LookupConfig(u16 DeviceId) {
	XIris_linear_regression_Config *ConfigPtr = NULL;

	int Index;

	for (Index = 0; Index < XPAR_XIRIS_LINEAR_REGRESSION_NUM_INSTANCES; Index++) {
		if (XIris_linear_regression_ConfigTable[Index].DeviceId == DeviceId) {
			ConfigPtr = &XIris_linear_regression_ConfigTable[Index];
			break;
		}
	}

	return ConfigPtr;
}

int XIris_linear_regression_Initialize(XIris_linear_regression *InstancePtr, u16 DeviceId) {
	XIris_linear_regression_Config *ConfigPtr;

	Xil_AssertNonvoid(InstancePtr != NULL);

	ConfigPtr = XIris_linear_regression_LookupConfig(DeviceId);
	if (ConfigPtr == NULL) {
		InstancePtr->IsReady = 0;
		return (XST_DEVICE_NOT_FOUND);
	}

	return XIris_linear_regression_CfgInitialize(InstancePtr, ConfigPtr);
}

#endif

