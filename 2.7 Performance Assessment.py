# Ask for user info
name = input("What is your name? ")
studentID = input("What is your studentID? ")

# Pre-determined correct number
correctNumber = 4

# Guessing loop
tries = 0
guess = None

while guess != correctNumber:
    guess = int(input("Please guess a number between 1 and 10..."))
    tries += 1

    if guess < correctNumber:
        print("You guessed too low")
    elif guess > correctNumber:
        print("You guessed too high")

# Correct guess message
print(f"Congratulations, {name}! You guessed the number in {tries} tries!\n")


# While loop demonstration

print("Output from the 'while' loop:")
counter = 1
while counter <= 5:
    print(f"{correctNumber} incremented by {counter} is {correctNumber + counter}")
    counter += 1


# For loop demonstration

print("\nOutput from the 'for' loop:")
for i in range(1, 6):
    print(f"{correctNumber} incremented by {i} is {correctNumber + i}")
