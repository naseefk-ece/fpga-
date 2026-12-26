
#include "random_forest.h"
#include "forest_model.h"

int random_forest(
    float tau1, float tau2, float tau3, float tau4,
    float p1, float p2, float p3, float p4,
    float g1, float g2, float g3, float g4
)
{
    #pragma HLS INTERFACE s_axilite port=tau1 bundle=CTRL
    #pragma HLS INTERFACE s_axilite port=tau2 bundle=CTRL
    #pragma HLS INTERFACE s_axilite port=tau3 bundle=CTRL
    #pragma HLS INTERFACE s_axilite port=tau4 bundle=CTRL

    #pragma HLS INTERFACE s_axilite port=p1 bundle=CTRL
    #pragma HLS INTERFACE s_axilite port=p2 bundle=CTRL
    #pragma HLS INTERFACE s_axilite port=p3 bundle=CTRL
    #pragma HLS INTERFACE s_axilite port=p4 bundle=CTRL

    #pragma HLS INTERFACE s_axilite port=g1 bundle=CTRL
    #pragma HLS INTERFACE s_axilite port=g2 bundle=CTRL
    #pragma HLS INTERFACE s_axilite port=g3 bundle=CTRL
    #pragma HLS INTERFACE s_axilite port=g4 bundle=CTRL

    #pragma HLS INTERFACE s_axilite port=return bundle=CTRL

    float x[NUM_FEATURES] = {
        tau1, tau2, tau3, tau4,
        p1, p2, p3, p4,
        g1, g2, g3, g4
    };

    #pragma HLS ARRAY_PARTITION variable=x complete dim=1

    // Single-precision accumulator
    float probability_sum = 0.0f;

    TREE_LOOP:
    for (int t = 0; t < NUM_TREES; t++)
    {
        int node = TREE_OFFSETS[t];

        NODE_LOOP:
        for (int d = 0; d < MAX_DEPTH; d++)
        {
            if (LEFT_CHILD[node] == -1)
            {
                break;
            }

            int feature = FEATURE[node];

            float threshold = THRESHOLD[node];

            if (x[feature] <= threshold)
            {
                node = LEFT_CHILD[node];
            }
            else
            {
                node = RIGHT_CHILD[node];
            }
        }

        probability_sum += PROBABILITY[node];
    }

    return (probability_sum > NUM_TREES * 0.5f) ? 1 : 0;
}
