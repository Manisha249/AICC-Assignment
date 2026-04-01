import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Step 1: Create Dataset
data = {
    "Area": [500, 800, 1000, 1200, 1500, 1800, 2000],
    "Price": [1000000, 1500000, 2000000, 2400000, 3000000, 3600000, 4000000]
}

df = pd.DataFrame(data)

# Step 2: Define Feature and Label
X = df[["Area"]]
y = df["Price"]

# Step 3: Train Model
model = LinearRegression()
model.fit(X, y)

# Step 4: Predict for dataset
df["Predicted_Price"] = model.predict(X)

# Step 5: Predict for new input (fixed warning)
new_area = pd.DataFrame([[1600]], columns=["Area"])
predicted_price = model.predict(new_area)

print("Predicted price for 1600 sq.ft:", predicted_price[0])

# Step 6: Plot Graph (Scatter + Regression Line)
plt.figure()

# Actual data points
plt.scatter(df["Area"], df["Price"])

# Regression line
plt.plot(df["Area"], df["Predicted_Price"])

plt.title("House Price Prediction")
plt.xlabel("Area (sq.ft)")
plt.ylabel("Price")
plt.show()