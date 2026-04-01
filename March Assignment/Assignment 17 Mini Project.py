# Assignment 17: Mini Project Proposal

# Step 1: Project Title
project_title = "House Price Prediction System"

# Step 2: Problem Statement
problem = """
Predict the price of a house based on features such as area, number of rooms,
location, and other factors. This helps buyers and sellers estimate property value.
"""

# Step 3: Dataset Information
dataset = {
    "name": "Housing Dataset",
    "features": ["Area", "Number_of_Rooms", "Location", "Age_of_House"],
    "label": "Price",
    "source": "Sample or online dataset (e.g., Kaggle)"
}

# Step 4: Algorithm Used
algorithm = "Linear Regression"

# Step 5: Expected Output
expected_output = """
The model will take house features as input and predict the estimated price.
For example, for a 1500 sq.ft house, it will output a predicted price value.
"""

# Step 6: Display Proposal
print("Project Title:\n", project_title)
print("\nProblem Statement:\n", problem)

print("\nDataset Details:")
for key, value in dataset.items():
    print(f"{key}: {value}")

print("\nAlgorithm Used:\n", algorithm)
print("\nExpected Output:\n", expected_output)