print("🧠 Welcome to the Quiz App!")

score = 0

# Question 1
answer = input("1. What is the capital of India? ")

if answer.lower() == "delhi":
    print("Correct!")
    score += 1
else:
    print("Wrong! The answer is Delhi.")

# Question 2
answer = input("2. Which planet is known as the Red Planet? ")

if answer.lower() == "mars":
    print("Correct!")
    score += 1
else:
    print("Wrong! The answer is Mars.")

# Question 3
answer = input("3. Who developed Python programming language? ")

if answer.lower() == "guido van rossum":
    print("Correct!")
    score += 1
else:
    print("Wrong! The answer is Guido van Rossum.")

print(f"\n🎉 Your final score is {score}/3")
