
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# 1. Load dataset
df = pd.read_csv("iris_dataset.csv")

# 2. Select input features
X = df[[
    'sepal length (cm)',
    'sepal width (cm)',
    'petal width (cm)'
]]

# 3. Select target variable
y = df['petal length (cm)']

# 4. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 5. Create Linear Regression model
model = LinearRegression()

# 6. Train model
model.fit(X_train, y_train)

# 7. Predict test data
y_pred = model.predict(X_test)

# 8. Extract weights and bias
print("TRAINED MODEL PARAMETERS")

print("Weight 1:", model.coef_[0])
print("Weight 2:", model.coef_[1])
print("Weight 3:", model.coef_[2])
print("Bias:", model.intercept_)

# 9. Evaluate model
print("\nMODEL PERFORMANCE")

print("MSE:", mean_squared_error(y_test, y_pred))
print("RMSE:", np.sqrt(mean_squared_error(y_test, y_pred)))
print("R2 Score:", r2_score(y_test, y_pred))

# 10. Compare actual and predicted values
results = pd.DataFrame({
    'Actual': y_test.values,
    'Predicted': y_pred
})

print("\nActual vs Predicted:")
print(results.head(10))

# 11. Save test results
results.to_csv("prediction_results.csv", index=False)
