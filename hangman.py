# Hangman game
import random
from time import sleep

praise = [
    "Nice job!",
    "Excellent!",
    "Stellar stuff!",
    "You rock!",
    "Amazing!",
    "Great work!"
]

words = [
    "carnival",
    "splendid",
    "household",
    "extra",
    "pungent",
    "forever",
    "tenacious",
    "gratify",
    "quagmire"
]

answer = random.choice(words)
answer_letters = []
for letter in answer:
    answer_letters.append(letter)

lives = 6
incorrect_letters = []
is_present = False

secret_letters = []
for _ in answer_letters:
    secret_letters.append("_")
secret_word = "".join(secret_letters)
print("\n========== Welcome to Hangman ==========")
print(f"The answer is {len(answer)} letters long. \nYou have {lives} lives.\n")
print(f"Word: {secret_word}\n")
sleep(0.7)

def get_user_input() -> str:
    while True:
        print("Choose a letter")
        user_input = input("> ").strip().lower()
        try:
            if (
                (user_input.isalpha()) and
                (len(user_input) == 1) and
                (user_input not in incorrect_letters)
            ) :
                return user_input
            elif user_input in incorrect_letters:
                print(f"{user_input} already guessed!")
            else:
                print("Invalid choice")
        except AttributeError:
            print("Please enter a letter")

def play_turn():        
    global lives
    global incorrect_letters
    global secret_letters
    # Get the user input from the previous function
    user_input = get_user_input()
    # Check if user input is present in answer
    if user_input in answer_letters:
        is_present = True
    else:
        is_present = False
    
    # If letter is in the answer
    if is_present == True:
        # Check whether the letter has already been guessed
        if user_input in secret_letters:
            print("\nYou've already guessed that letter.")
            sleep(1)
        else:
            # If letter hasn't been guessed yet, announce success
            print(f"\nYes, '{user_input}' is in the word!")
            sleep(0.7)
            random_praise = random.choice(praise)
            print(f"{random_praise}\n")

    else:
        # If letter is not in the answer
        print(f"\nSorry, '{user_input}' is not in the word.")
        sleep(0.7) 
        lives -= 1
        if lives == 1:
            print(f"You have {lives} life remaining.\n")
        else:    
            print(f"You have {lives} lives remaining.\n")

        # Add the incorrect letter to the list of incorrect letters
        incorrect_letters.append(user_input)
    
    # Put correctly guessed letter in its appropriate spot
    for i, letter in enumerate(answer_letters):
        if user_input == letter:
            secret_letters[i] = answer_letters[i]
        else:
            continue
    
    # Brief pause before showing guessed letters and guess progress
    sleep(0.7)

    # Keep track of incorrectly guessed letters
    letter_tracker = ", ".join(incorrect_letters)
    print("*" * 40)
    print(f"Guessed letters: {letter_tracker}")  
    print("*" * 40)
    sleep(0.7)
    # Join array of letters together for cleaner visual
    secret_word = "".join(secret_letters)
    print(f"\n{secret_word}\n")

def play_hangman():
    global lives

    # Continue game loop until word is guessed or lives == 0
    while lives > 0 and secret_letters != answer_letters:
        play_turn()
   
    # Determine win or loss
    if lives > 0 and secret_letters == answer_letters:
        secret_word = "".join(secret_letters)
        print("========== You won! ==========")
        print(f"The word is '{secret_word}'.")
    else:
        print("********** You lose **********")
        print("You're out of lives! Game over...")
        print(f"The word was '{answer}'.")

    # Reset global variable "lives" to 6
    lives = 6

if __name__ == "__main__":
    play_hangman()