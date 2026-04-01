# Assignment 14: Spam Classifier Design

# Step 1: Define Features (what the model looks at)
features = [
    "email_text",          # content of email
    "number_of_links",     # count of URLs
    "sender_address",      # email sender
    "subject_keywords",    # words like 'free', 'win'
    "message_length"       # size of email
]

print("Features used for spam detection:")
print(features)


# Step 2: Define Data Needed
data_required = {
    "emails": "Collection of emails (spam and non-spam)",
    "labels": "Each email marked as Spam or Not Spam",
    "user_reports": "Feedback from users marking spam"
}

print("\nData required:")
for key, value in data_required.items():
    print(f"{key}: {value}")


# Step 3: Define Output
output = ["Spam", "Not Spam"]
print("\nPossible Outputs:", output)


# Step 4: Possible Mistakes
mistakes = {
    "false_positive": "Important email marked as spam",
    "false_negative": "Spam email marked as not spam"
}

print("\nPossible Mistakes:")
for key, value in mistakes.items():
    print(f"{key}: {value}")


# Step 5: Simple Logic Example
email_example = {
    "text": "You won a free lottery! Click now!",
    "links": 2,
    "keyword_flag": True
}

# Simple rule-based decision (for understanding)
if email_example["links"] > 1 or email_example["keyword_flag"]:
    prediction = "Spam"
else:
    prediction = "Not Spam"

print("\nExample Prediction:", prediction)