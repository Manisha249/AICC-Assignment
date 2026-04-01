from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Step 1: Training Data (Simple)
reviews = [
    "I love this movie",
    "This film was amazing",
    "I hate this movie",
    "This film was terrible",
    "It was a great experience",
    "Worst movie ever"
]

labels = ["Positive", "Positive", "Negative", "Negative", "Positive", "Negative"]

# Step 2: Convert text to numbers
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(reviews)

# Step 3: Train Model
model = MultinomialNB()
model.fit(X, labels)

# Step 4: Test on New Reviews
test_reviews = [
    "I really love this film",
    "This movie is terrible",
    "Amazing experience",
    "I hate this",
    "It was great"
]

X_test = vectorizer.transform(test_reviews)
predictions = model.predict(X_test)

# Step 5: Display Results
print("Sentiment Analysis Results:\n")

for review, pred in zip(test_reviews, predictions):
    print(f"Review: {review}")
    print(f"Predicted Sentiment: {pred}\n")