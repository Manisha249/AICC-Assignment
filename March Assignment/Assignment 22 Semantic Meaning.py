# Assignment 22: Semantic Meaning

# Step 1: Define Word Pairs
word_pairs = [
    ("happy", "joyful"),
    ("car", "vehicle"),
    ("big", "large"),
    ("teacher", "student"),
    ("hot", "cold")
]

print("Word Pairs:\n")
for w1, w2 in word_pairs:
    print(f"{w1} - {w2}")

# Step 2: Explain Semantic Similarity
similarity_explanation = {
    ("happy", "joyful"): "Both words express similar emotions of happiness (high similarity)",
    ("car", "vehicle"): "A car is a type of vehicle (moderate to high similarity)",
    ("big", "large"): "Both describe size and are nearly identical in meaning (high similarity)",
    ("teacher", "student"): "Related in context but opposite roles (low to moderate similarity)",
    ("hot", "cold"): "Opposite meanings (low similarity)"
}

print("\nSemantic Similarity Explanation:\n")

for pair, explanation in similarity_explanation.items():
    print(f"{pair[0]} - {pair[1]}: {explanation}")