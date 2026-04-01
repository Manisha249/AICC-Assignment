# Assignment 18: Text Challenges

# Step 1: Create 20 Messy Sentences
sentences = [
    "hey!!! how r u?? 😄",
    "I luv this movie sooo much!!!",
    "whats ur plan 2day?",
    "omg this is gr8 😂",
    "plzz send me d notes",
    "I cant beleive this happend",
    "LOL that was funny 🤣",
    "gud mrng!! hv a nice day",
    "this is awsomeee",
    "where r u now???",
    "im so tiredd",
    "bcoz of rain cant come",
    "thx for ur help 😊",
    "meet me @ 5pm",
    "heyyy wassup!!!",
    "this is not gud",
    "u did grt job 👍",
    "sry for late reply",
    "wt r u doing??",
    "okkk see u soon"
]

print("Messy Sentences:\n")
for i, s in enumerate(sentences, 1):
    print(f"{i}. {s}")

# Step 2: Identify Issues
issues = {
    "slang": ["r → are", "luv → love", "gr8 → great", "u → you", "bcoz → because"],
    "emojis": ["😄", "😂", "🤣", "😊", "👍"],
    "typos": ["beleive → believe", "happend → happened", "awsomeee → awesome", "tiredd → tired"]
}

print("\nIdentified Issues:\n")
for key, value in issues.items():
    print(f"{key}: {value}")

# Step 3: Preprocessing Steps
preprocessing_steps = [
    "Convert text to lowercase",
    "Remove punctuation and special characters",
    "Replace slang words with correct words",
    "Remove or convert emojis to text",
    "Correct spelling mistakes",
    "Tokenization (split text into words)",
    "Remove stopwords (optional)"
]

print("\nPreprocessing Steps:\n")
for step in preprocessing_steps:
    print("-", step)