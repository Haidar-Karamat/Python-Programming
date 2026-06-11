import random

digits = 6
otp = random.randint(10**(digits-1), 10**digits - 1)
print(f"Six digits otp is {otp}")

questions = [
    {
        "question": "What is 2 ** 3?",
        "options": ["5", "6", "8", "9"],
        "correct": 2
    },
    {
        "question": "Keyword to define a function?",
        "options": ["function", "def", "func", "define"],
        "correct": 1
    },
    {
        "question": "Which is immutable?",
        "options": ["Tuple", "Dictionary", "Set", "List"],
        "correct": 0
    }
]

q = random.choice(questions)

print("Question:", q["question"])
for i, option in enumerate(q["options"]):
    print(f"{i + 1}. {option}")

user_answer = int(input("Enter your answer (1-4): ")) - 1

if user_answer == q["correct"]:
    print("Correct!")
else:
    print("Incorrect. Try again!")