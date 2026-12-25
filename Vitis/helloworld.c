#include <stdio.h>
#include "platform.h"
#include "xparameters.h"
#include "xiris_linear_regression.h"

XIris_linear_regression accelerator;

// Convert float to 32-bit register data
u32 float_to_uint(float value)
{
    union {
        float f;
        u32 u;
    } data;

    data.f = value;
    return data.u;
}

// Convert register data back to float
float uint_to_float(u32 value)
{
    union {
        float f;
        u32 u;
    } data;

    data.u = value;
    return data.f;
}

int main()
{
    init_platform();

    int status;
    float x1 = 5.1f;
    float x2 = 3.5f;
    float x3 = 0.2f;

    float prediction;
    u32 result;

    printf("\r\nIris Linear Regression\r\n");
    printf("--------------------------\r\n");

    // Initialize accelerator
    status = XIris_linear_regression_Initialize(
        &accelerator,
		XPAR_XIRIS_LINEAR_REGRESSION_0_DEVICE_ID
    );

    if (status != XST_SUCCESS)
    {
        printf("Initialization failed\r\n");
        cleanup_platform();
        return -1;
    }

    // Send inputs to FPGA
    XIris_linear_regression_Set_x1(
        &accelerator, float_to_uint(x1));

    XIris_linear_regression_Set_x2(
        &accelerator, float_to_uint(x2));

    XIris_linear_regression_Set_x3(
        &accelerator, float_to_uint(x3));

    // Start hardware computation
    XIris_linear_regression_Start(&accelerator);

    // Wait for completion
    while (!XIris_linear_regression_IsDone(
        &accelerator));

    // Read prediction
    result = XIris_linear_regression_Get_return(
        &accelerator);

    prediction = uint_to_float(result);

    // Display results
    printf("Sepal Length : %.2f cm\r\n", x1);
    printf("Sepal Width  : %.2f cm\r\n", x2);
    printf("Petal Width  : %.2f cm\r\n", x3);

    printf("Predicted Petal Length: %.6f cm\r\n",
           prediction);

    printf("Actual Petal Length   : 1.4 cm\r\n");

    cleanup_platform();

    return 0;
}
