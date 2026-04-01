import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create Sample Dataset (Study Hours vs Marks)
data = {
    "Student": ["A", "B", "C", "D", "E", "F", "G", "H"],
    "Study_Hours": [2, 4, 6, 3, 5, 7, 8, 4],
    "Marks": [50, 60, 70, 55, 65, 80, 90, 62]
}

df = pd.DataFrame(data)

# -----------------------------
# 1. Bar Chart (Student vs Marks)
# -----------------------------
plt.figure()
plt.bar(df["Student"], df["Marks"])
plt.title("Marks of Students")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# -----------------------------
# 2. Pie Chart (Marks Distribution Category)
# -----------------------------
# Create categories
df["Category"] = pd.cut(df["Marks"],
                       bins=[0, 60, 75, 100],
                       labels=["Low", "Medium", "High"])

category_counts = df["Category"].value_counts()

plt.figure()
plt.pie(category_counts, labels=category_counts.index, autopct='%1.1f%%')
plt.title("Marks Category Distribution")
plt.show()

# -----------------------------
# 3. Histogram (Study Hours Distribution)
# -----------------------------
plt.figure()
plt.hist(df["Study_Hours"], bins=5)
plt.title("Study Hours Distribution")
plt.xlabel("Hours")
plt.ylabel("Frequency")
plt.show()
