import random

number = random.randint(1, 100)
count = 0

print("Number Guessing Game")
print("Guess a number between 1 and 100")

while True:
    try:
        guess = int(input("Enter number: "))

        if guess < 1 or guess > 100:
            print("Enter number from 1 to 100")
            continue

        count = count + 1

        if guess > number:
            print("Too High")
        elif guess < number:
            print("Too Low")
        else:
            print("Correct Guess!")
            print("Total attempts:", count)
            break

    except ValueError:
        print("Please enter a valid number")