import random
characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"

passwordLength = input("Enter the desired password length: ")
if not passwordLength.isdigit():
    print("Invalid input. Please enter a number.")
else:
    passwordLength = int(passwordLength)

    password = ""

    for i in range(passwordLength):
        password = password + random.choice(characters)

    print("Generated Password:", password)
