# model_training.py
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# Load dataset (replace with your dataset path)
# Example dataset columns: ['temperature', 'voltage', 'cycles', 'health']
data = pd.read_csv("battery_dataset.csv")

# Features and target
X = data[['temperature', 'voltage', 'cycles']]
y = data['health']   # Battery State of Health (SoH)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Accuracy check
score = model.score(X_test, y_test)
print(f"Model Accuracy: {score*100:.2f}%")

# Plot results
plt.scatter(y_test, y_pred, color="blue")
plt.xlabel("Actual Battery Health (SoH)")
plt.ylabel("Predicted Battery Health (SoH)")
plt.title("Battery Health Prediction")
plt.show()