import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create Dataset
data = {
    "Study_Hours": [1,2,3,4,5,6,7,8,9,10],
    "Marks": [40,45,50,55,65,70,75,85,90,95]
}

df = pd.DataFrame(data)

print("Dataset:")
print(df)

# Step 2: Define Features and Label
X = df[["Study_Hours"]]   # Feature
y = df["Marks"]           # Label

print("\nFeature (Study Hours):")
print(X.head())

print("\nLabel (Marks):")
print(y.head())

# Step 3: Plot Relationship
plt.figure()
plt.scatter(df["Study_Hours"], df["Marks"])
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()

# Step 4: Simple Prediction using Linear Relationship
# (Manual simple relation: Marks ≈ 5 * Study Hours + 35)

def predict_marks(hours):
    return 5 * hours + 35

# Example prediction
hours = 6
predicted = predict_marks(hours)

print(f"\nPredicted Marks for {hours} study hours:", predicted)