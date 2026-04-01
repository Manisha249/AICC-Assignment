import numpy as np
from sklearn.neighbors import NearestNeighbors

# Step 1: Create User Preference Dataset
# Columns: [Action, Comedy, Drama]
users = {
    "User_A": [5, 3, 2],
    "User_B": [4, 3, 2],
    "User_C": [1, 5, 4],
    "User_D": [5, 2, 1]
}

user_names = list(users.keys())
data = np.array(list(users.values()))

# Step 2: Apply KNN
knn = NearestNeighbors(n_neighbors=2, metric='euclidean')
knn.fit(data)

# Step 3: Find nearest neighbors for a user
target_user = 0  # User_A
distances, indices = knn.kneighbors([data[target_user]])

print("Target User:", user_names[target_user])
print("\nNearest Neighbors:")

for i in range(1, len(indices[0])):  # skip itself
    neighbor_index = indices[0][i]
    print(user_names[neighbor_index], "Distance:", distances[0][i])

# Step 4: Simple Recommendation Logic
movies = ["Movie1", "Movie2", "Movie3", "Movie4"]

# Assume ratings by users (same order as above)
ratings = {
    "User_A": [5, 3, 0, 0],
    "User_B": [5, 3, 4, 0],
    "User_C": [1, 5, 4, 5],
    "User_D": [5, 2, 0, 0]
}

# Recommend movies liked by nearest neighbor but not watched by User_A
target_ratings = ratings["User_A"]
neighbor = user_names[indices[0][1]]
neighbor_ratings = ratings[neighbor]

recommended = []
for i in range(len(movies)):
    if target_ratings[i] == 0 and neighbor_ratings[i] > 3:
        recommended.append(movies[i])

print("\nRecommended Movies for User_A:")
print(recommended)