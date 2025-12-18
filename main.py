#  We are going to write a program that generates a number and asks the user to guess it.
#  If the player's guess is higher than the actual number, the program display's "Lower number please". Similarly, if the user's guess is too low, the program prints "higher number please" when the user guesses the correct number, the program displays the number of guesses the player used to arrive at the correct number.

import random

def perfect_guess_game():
    number_to_guessses = random.randint(1, 100)
    number_of_guesses = 0
    guessed = False

    print("Welcome to the Perfect Guess Game!")
    print("I have selected a number between 1 and 100. Can you guess it?")

    while not guessed:
        try:
            user_guess = int(input("Enter your guess: "))
            if user_guess < 1 or user_guess > 100:
                print("Please guess a number within the range of 1 to 100.")
                continue
            number_of_guesses += 1

            if user_guess < number_to_guessses:
                print("Higher number please.")
            elif user_guess > number_to_guessses:
                print("Lower number please.")
            else:
                guessed = True
                print(f"Congratulations! You've guessed the correct number {number_to_guessses} in {number_of_guesses} attempts.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
            # return number_of_guesses
perfect_guess_game()     