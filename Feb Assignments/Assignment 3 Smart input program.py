# Smart Input Program

def categorize_age(age):
    if age <= 12:
        return "Child"
    elif 13 <= age <= 19:
        return "Teenager"
    elif 20 <= age <= 59:
        return "Adult"
    else:
        return "Senior Citizen"


# Taking user input
name = input("Enter your name: ").strip().title()

# Age validation
while True:
    try:
        age = int(input("Enter your age: "))
        if age > 0:
            break
        else:
            print("Please enter a valid positive age.")
    except ValueError:
        print("Age must be a number. Try again.")

hobby = input("Enter your hobby: ").strip().capitalize()

# Get age category
age_group = categorize_age(age)

# Personalized message
print("\n===== Personalized Summary =====")
print(f"Hi {name}! ")
print(f"At {age}, you fall under the category: {age_group}.")
print(f"It's awesome that you enjoy {hobby}! ")
print("Keep pursuing your passion and achieving great things!")