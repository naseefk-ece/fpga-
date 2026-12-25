#include <iostream>
#include <cmath>
#include "linear_regression.h"

using namespace std;

int main()
{
    float x1 = 5.1f;
    float x2 = 3.5f;
    float x3 = 0.2f;

    float actual = 1.4f;

    float predicted = Iris_Linear_Regression(x1, x2, x3);

    double expected =
        0.7228146259066679 * x1
        - 0.6358164939643194 * x2
        + 1.4675240315042082 * x3
        - 0.2621959025887066;

    cout << "Actual Petal Length: " << actual << endl;
    cout << "Predicted Petal Length: " << predicted << endl;
    cout << "Expected Model Output: " << expected << endl;

    if (fabs(predicted - expected) < 0.0001)
    {
        cout << "TEST PASSED" << endl;
        return 0;
    }

    cout << "TEST FAILED" << endl;
    return 1;
}