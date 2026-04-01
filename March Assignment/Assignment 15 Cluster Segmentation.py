import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# Step 1: Create Dataset
data = {
    "Customer_ID": [1,2,3,4,5,6,7,8,9,10],
    "Annual_Income": [15, 20, 25, 30, 45, 50, 55, 60, 70, 80],
    "Spending_Score": [39, 81, 6, 77, 40, 76, 6, 94, 3, 90]
}

df = pd.DataFrame(data)

# Step 2: Select Features
X = df[["Annual_Income", "Spending_Score"]]

# -----------------------------
# Step 3: Elbow Method
# -----------------------------
wcss = []

for k in range(1, 10):
    kmeans = KMeans(n_clusters=k, random_state=42)
    kmeans.fit(X)
    wcss.append(kmeans.inertia_)

# Plot Elbow Graph
plt.figure()
plt.plot(range(1, 10), wcss, marker='o')
plt.title("Elbow Method")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("WCSS")
plt.show()

# -----------------------------
# Step 4: Apply K-Means (K=3)
# -----------------------------
kmeans = KMeans(n_clusters=3, random_state=42)
df["Cluster"] = kmeans.fit_predict(X)

# -----------------------------
# Step 5: Plot Clusters
# -----------------------------
plt.figure()

# Plot data points
plt.scatter(df["Annual_Income"], df["Spending_Score"])

# Plot centroids
centroids = kmeans.cluster_centers_
plt.scatter(centroids[:, 0], centroids[:, 1], marker='X')

plt.title("Customer Segmentation")
plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.show()

# -----------------------------
# Step 6: Display Clusters
# -----------------------------
for i in range(3):
    print(f"\nCluster {i} Customers:")
    print(df[df["Cluster"] == i])