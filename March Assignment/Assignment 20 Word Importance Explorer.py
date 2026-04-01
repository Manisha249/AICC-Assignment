from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd

# Step 1: Create 5 Documents
documents = [
    "Machine learning is very useful for data analysis",
    "Data science includes machine learning and data analysis",
    "Artificial intelligence and machine learning are related fields",
    "Data analysis is important in science and business",
    "Machine learning helps in building intelligent systems"
]

print("Documents:\n")
for i, doc in enumerate(documents, 1):
    print(f"{i}. {doc}")

# Step 2: Apply TF-IDF
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(documents)

# Convert to DataFrame for better view
feature_names = vectorizer.get_feature_names_out()
df = pd.DataFrame(tfidf_matrix.toarray(), columns=feature_names)

print("\nTF-IDF Matrix:\n")
print(df)

# Step 3: Find Top Keywords for Each Document
print("\nTop Keywords per Document:\n")

for i, row in df.iterrows():
    top_words = row.sort_values(ascending=False).head(3)
    print(f"Document {i+1} Top Words:")
    print(top_words)
    print()