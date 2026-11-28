import random
import os

# Find the word list
word_file = "google-10000-english-no-swears.txt"

if not os.path.exists(word_file):
    word_file = "/storage/emulated/0/Pydroid3/google-10000-english-no-swears.txt"

# Load words
with open(word_file, "r") as file:
    words = []

    for word in file:
        word = word.strip().lower()

        if word:
            words.append(word)

# Choose a random word
secret_word = random.choice(words)

# Game variables
guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 6

print("Welcome to Hangman!")
print("Guess the word one letter at a time.")

while wrong_guesses < max_wrong_guesses:

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Wrong guesses:", wrong_guesses, "/", max_wrong_guesses)

    guess = input("Guess a letter: ").lower().strip()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter one letter only.")
        continue

    # Check repeated guess
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check the guess
    if guess in secret_word:
        print("Correct!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")

    # Check if the player has guessed the whole word
    if all(letter in guessed_letters for letter in secret_word):
        print("\nYou won!")
        print("The word was:", secret_word)
        break

else:
    print("\nGame over!")
    print("The word was:", secret_word)
