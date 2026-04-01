import string
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

# Step 1: Sample Text
text = "Hello!!! This is a SAMPLE text, with punctuation... and some stopwords."

print("Original Text:\n", text)

# Step 2: Convert to lowercase
text = text.lower()

# Step 3: Remove punctuation
text = text.translate(str.maketrans('', '', string.punctuation))

# Step 4: Remove stopwords
words = text.split()
cleaned_words = [word for word in words if word not in ENGLISH_STOP_WORDS]

# Step 5: Join cleaned words
cleaned_text = " ".join(cleaned_words)

print("\nCleaned Text:\n", cleaned_text)

# Step 6: Test with another sentence
test_text = "Hey!!! How are you doing today? I hope everything is going well."

print("\nTest Text:\n", test_text)

# Apply same cleaning
test_text = test_text.lower()
test_text = test_text.translate(str.maketrans('', '', string.punctuation))
words = test_text.split()
cleaned_words = [word for word in words if word not in ENGLISH_STOP_WORDS]
cleaned_test_text = " ".join(cleaned_words)

print("\nCleaned Test Text:\n", cleaned_test_text)