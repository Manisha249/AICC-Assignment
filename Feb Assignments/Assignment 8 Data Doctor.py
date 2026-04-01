import pandas as pd

# Step 1: Create a Sample Dataset (modified values)
data = {
    "Name": ["Anita", "Rahul", "anita", "Kiran", None, "Rahul"],
    "Age": [24, 28, 24, None, 21, 28],
    "City": ["Bangalore", "Mumbai", "bangalore", "Delhi", "Delhi", "Mumbai"]
}

df = pd.DataFrame(data)

print("Original Dataset:\n", df)

# Step 2: Identify Missing Values
print("\nMissing Values Count:")
print(df.isna().sum())

# Step 3: Handle Missing Values
# Fill Name with 'Not Available'
df["Name"] = df["Name"].fillna("Not Available")

# Fill Age with median instead of mean (changed logic)
df["Age"] = df["Age"].fillna(df["Age"].median())

# Step 4: Standardize Text FIRST (changed order)
df["Name"] = df["Name"].str.strip().str.lower()
df["City"] = df["City"].str.strip().str.lower()

# Step 5: Remove Duplicates (after standardization)
df = df.drop_duplicates()

# Step 6: Reset index (new step added)
df = df.reset_index(drop=True)

# Step 7: Show Cleaned Dataset
print("\nCleaned Dataset:\n", df)