import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn import tree
import matplotlib.pyplot as plt

# Step 1: Create Dataset
data = {
    "Weather": ["Sunny", "Sunny", "Overcast", "Rainy", "Rainy", "Rainy", "Overcast", "Sunny"],
    "Temperature": ["Hot", "Hot", "Hot", "Mild", "Cool", "Cool", "Mild", "Cool"],
    "Humidity": ["High", "High", "High", "High", "Normal", "Normal", "Normal", "High"],
    "Wind": ["Weak", "Strong", "Weak", "Weak", "Weak", "Strong", "Strong", "Weak"],
    "Play": ["No", "No", "Yes", "Yes", "Yes", "No", "Yes", "No"]
}

df = pd.DataFrame(data)

# Step 2: Convert categorical data to numbers
df_encoded = pd.get_dummies(df.drop("Play", axis=1))
y = df["Play"]

# Step 3: Train Decision Tree
model = DecisionTreeClassifier()
model.fit(df_encoded, y)

# Step 4: Plot Decision Tree
plt.figure(figsize=(12, 8))
tree.plot_tree(model, feature_names=df_encoded.columns, class_names=["No", "Yes"], filled=True)
plt.show()