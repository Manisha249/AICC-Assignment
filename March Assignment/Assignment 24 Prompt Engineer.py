# Assignment 24: Prompt Engineer

# Step 1: Define Weak vs Strong Prompts

prompts = {
    "Resume": {
        "Weak": "Write a resume",
        "Strong": "Create a professional resume for an Electronics and Communication Engineering student with skills in Python, ML, and FPGA projects. Include education, skills, and projects."
    },
    
    "Business Idea": {
        "Weak": "Give a business idea",
        "Strong": "Suggest a unique business idea in the electronics field suitable for a student entrepreneur, including problem, solution, and target customers."
    },
    
    "Study Plan": {
        "Weak": "Make a study plan",
        "Strong": "Create a 5-hour daily study plan for a student preparing for GATE in Electronics, including morning and night sessions with breaks."
    }
}

# Step 2: Display Prompts
print("Weak vs Strong Prompts:\n")

for category, types in prompts.items():
    print(f"{category}:")
    print(" Weak Prompt  :", types["Weak"])
    print(" Strong Prompt:", types["Strong"])
    print()

# Step 3: Comparison Explanation
comparison = """
Weak prompts are vague and lack details, leading to generic outputs.
Strong prompts are specific, detailed, and include context, which results in more accurate and useful responses.
"""

print("Comparison:\n", comparison)