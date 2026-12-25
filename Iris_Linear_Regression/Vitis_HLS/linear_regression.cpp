#include "linear_regression.h"

float Iris_Linear_Regression(
    float x1,
    float x2,
    float x3
)
{
    #pragma HLS INTERFACE s_axilite port=x1 bundle=CTRL
    #pragma HLS INTERFACE s_axilite port=x2 bundle=CTRL
    #pragma HLS INTERFACE s_axilite port=x3 bundle=CTRL
    #pragma HLS INTERFACE s_axilite port=return bundle=CTRL

    const float w1 = 0.7228146259066679f;
    const float w2 = -0.6358164939643194f;
    const float w3 = 1.4675240315042082f;
    const float bias = -0.2621959025887066f;

    float result = (w1 * x1) +
                   (w2 * x2) +
                   (w3 * x3) +
                   bias;

    return result;
}