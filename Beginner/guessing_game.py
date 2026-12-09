import random

print("I am going to think of a number between 1 and 100.")

# MAIN LOOP
while True:
    number = random.randint(1, 100)
    attempts = 0

    # GUESSING LOOP
    while True: 
        attempts += 1
        guess = int(input("What is your guess? "))
        if guess == number:
            print("Correct!")
            print(f"It took you {attempts} attempts!")
            retry = input("Want to play again? (Y/N) ")
            break
        elif guess > number:
            print("Too high!")
        else:
            print("Too low!")
    if retry == "N":
        break