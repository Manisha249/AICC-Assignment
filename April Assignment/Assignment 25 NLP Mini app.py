import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from collections import Counter

# Download required datasets
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

def extract_keywords(text, num_keywords=5):
    # Convert to lowercase
    text = text.lower()
    
    # Tokenize words
    words = word_tokenize(text)
    
    # Remove punctuation and non-alphanumeric words
    words = [word for word in words if word.isalnum()]
    
    # Remove stopwords
    stop_words = set(stopwords.words('english'))
    words = [word for word in words if word not in stop_words]
    
    # Count word frequency
    freq = Counter(words)
    
    # Get top keywords
    keywords = freq.most_common(num_keywords)
    
    return keywords

# Input paragraph
text = input("Enter your paragraph:\n")

keywords = extract_keywords(text)

print("\nTop Keywords:")
for word, count in keywords:
    print(f"{word} : {count}")