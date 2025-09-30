import random
questions = [
    ("What is the capital of France?", ["A. Berlin", "B. Paris", "C. Rome", "D. Madrid"], "B"),
    ("Which language is used for web apps?", ["A. Python", "B. Java", "C. JavaScript", "D. C++"], "C"),
    ("What is 5 + 7?", ["A. 10", "B. 11", "C. 12", "D. 13"], "C"),
]

random.shuffle(questions)
score = 0

for text, choices, answer in questions:
    print(text)
    for c in choices:
        print(c)
    user_answer = input("Your answer: ")
    if user_answer == answer:
        print("Correct!")
        score = score + 1
    else:
        print("Wrong! Correct:", answer)

print("Your Score:", score, "/", len(questions))
