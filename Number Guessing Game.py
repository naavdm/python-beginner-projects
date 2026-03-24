random = __import__("random")
secretNumber = random.randint(1, 10)
print("Guess the secret number between 1 and 10")

attempts = 0
guessCorrectly = False

while guessCorrectly == False:
    guess = int(input("Enter your guess:"))
    print("Your guess is " + str(guess))
    attempts += 1
    if guess == secretNumber:
        print("Congratulations! You guessed the secret number.")
        print("You guessed it in " + str(attempts) + " attempts.")
        guessCorrectly = True
    elif guess < secretNumber:
        print("Your guess is too low.")
    else:
        print("Your guess is too high.")
