# #Guessing Game
#Mubeen Ahmed Jawad
#mubeenjawad87@gmail.com

import sys
import random

def get_user_range():
    """Prompt the user to input the number range for the guessing game."""
    print("Enter a number range for the system to generate a random number.")
    while True:
        try:
            start = int(input("Enter first number for range: "))
            end = int(input("Enter second number for range: "))
            if start == end:
                print("Range must include at least two different numbers. Try again.")
                continue
            return min(start, end), max(start, end)
        except ValueError:
            print("Please enter valid integers.")


def generate_random_number(start, end):
    """Generate a random integer between the start and end values (inclusive)."""
    return random.randint(start, end)


def ask_play_again():
    """Ask the user if they want to play again."""
    while True:
        selection = input("Do you want to play again? (y/n): ").strip().lower()
        if selection == 'y':
            return True
        elif selection == 'n':
            print("Thank you for playing!")
            sys.exit()
        else:
            print("Invalid input. Please enter 'y' or 'n'.")


def play_game():
    """Main game logic."""
    print("\n" + "*" * 40)
    print("Welcome to the Guessing Game!")
    print("*" * 40 + "\n")

    start_range, end_range = get_user_range()
    print(f"You selected a range from {start_range} to {end_range}.\n")

    target = generate_random_number(start_range, end_range)
    max_attempts = 5

    print(f"The system has chosen a number. You have {max_attempts} attempts to guess it.\n")

    for attempt in range(1, max_attempts + 1):
        try:
            guess = int(input(f"Attempt {attempt} - Enter your guess: "))
        except ValueError:
            print("Invalid input. Please enter an integer.\n")
            continue

        if guess == target:
            print("🎉 Congratulations! You guessed the correct number!\n")
            break
        else:
            print("❌ Incorrect guess. Try again.\n")

    else:
        print(f"\nGame Over! The correct number was: {target}\n")

    if ask_play_again():
        play_game()


if __name__ == "__main__":
    play_game()


