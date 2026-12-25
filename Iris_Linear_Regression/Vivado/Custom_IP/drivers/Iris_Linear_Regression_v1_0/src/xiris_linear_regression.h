// ==============================================================
// Vitis HLS - High-Level Synthesis from C, C++ and OpenCL v2022.2 (64-bit)
// Tool Version Limit: 2019.12
// Copyright 1986-2022 Xilinx, Inc. All Rights Reserved.
// ==============================================================
#ifndef XIRIS_LINEAR_REGRESSION_H
#define XIRIS_LINEAR_REGRESSION_H

#ifdef __cplusplus
extern "C" {
#endif

/***************************** Include Files *********************************/
#ifndef __linux__
#include "xil_types.h"
#include "xil_assert.h"
#include "xstatus.h"
#include "xil_io.h"
#else
#include <stdint.h>
#include <assert.h>
#include <dirent.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
#include <stddef.h>
#endif
#include "xiris_linear_regression_hw.h"

/**************************** Type Definitions ******************************/
#ifdef __linux__
typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;
#else
typedef struct {
    u16 DeviceId;
    u64 Ctrl_BaseAddress;
} XIris_linear_regression_Config;
#endif

typedef struct {
    u64 Ctrl_BaseAddress;
    u32 IsReady;
} XIris_linear_regression;

typedef u32 word_type;

/***************** Macros (Inline Functions) Definitions *********************/
#ifndef __linux__
#define XIris_linear_regression_WriteReg(BaseAddress, RegOffset, Data) \
    Xil_Out32((BaseAddress) + (RegOffset), (u32)(Data))
#define XIris_linear_regression_ReadReg(BaseAddress, RegOffset) \
    Xil_In32((BaseAddress) + (RegOffset))
#else
#define XIris_linear_regression_WriteReg(BaseAddress, RegOffset, Data) \
    *(volatile u32*)((BaseAddress) + (RegOffset)) = (u32)(Data)
#define XIris_linear_regression_ReadReg(BaseAddress, RegOffset) \
    *(volatile u32*)((BaseAddress) + (RegOffset))

#define Xil_AssertVoid(expr)    assert(expr)
#define Xil_AssertNonvoid(expr) assert(expr)

#define XST_SUCCESS             0
#define XST_DEVICE_NOT_FOUND    2
#define XST_OPEN_DEVICE_FAILED  3
#define XIL_COMPONENT_IS_READY  1
#endif

/************************** Function Prototypes *****************************/
#ifndef __linux__
int XIris_linear_regression_Initialize(XIris_linear_regression *InstancePtr, u16 DeviceId);
XIris_linear_regression_Config* XIris_linear_regression_LookupConfig(u16 DeviceId);
int XIris_linear_regression_CfgInitialize(XIris_linear_regression *InstancePtr, XIris_linear_regression_Config *ConfigPtr);
#else
int XIris_linear_regression_Initialize(XIris_linear_regression *InstancePtr, const char* InstanceName);
int XIris_linear_regression_Release(XIris_linear_regression *InstancePtr);
#endif

void XIris_linear_regression_Start(XIris_linear_regression *InstancePtr);
u32 XIris_linear_regression_IsDone(XIris_linear_regression *InstancePtr);
u32 XIris_linear_regression_IsIdle(XIris_linear_regression *InstancePtr);
u32 XIris_linear_regression_IsReady(XIris_linear_regression *InstancePtr);
void XIris_linear_regression_EnableAutoRestart(XIris_linear_regression *InstancePtr);
void XIris_linear_regression_DisableAutoRestart(XIris_linear_regression *InstancePtr);
u32 XIris_linear_regression_Get_return(XIris_linear_regression *InstancePtr);

void XIris_linear_regression_Set_x1(XIris_linear_regression *InstancePtr, u32 Data);
u32 XIris_linear_regression_Get_x1(XIris_linear_regression *InstancePtr);
void XIris_linear_regression_Set_x2(XIris_linear_regression *InstancePtr, u32 Data);
u32 XIris_linear_regression_Get_x2(XIris_linear_regression *InstancePtr);
void XIris_linear_regression_Set_x3(XIris_linear_regression *InstancePtr, u32 Data);
u32 XIris_linear_regression_Get_x3(XIris_linear_regression *InstancePtr);

void XIris_linear_regression_InterruptGlobalEnable(XIris_linear_regression *InstancePtr);
void XIris_linear_regression_InterruptGlobalDisable(XIris_linear_regression *InstancePtr);
void XIris_linear_regression_InterruptEnable(XIris_linear_regression *InstancePtr, u32 Mask);
void XIris_linear_regression_InterruptDisable(XIris_linear_regression *InstancePtr, u32 Mask);
void XIris_linear_regression_InterruptClear(XIris_linear_regression *InstancePtr, u32 Mask);
u32 XIris_linear_regression_InterruptGetEnabled(XIris_linear_regression *InstancePtr);
u32 XIris_linear_regression_InterruptGetStatus(XIris_linear_regression *InstancePtr);

#ifdef __cplusplus
}
#endif

#endif
