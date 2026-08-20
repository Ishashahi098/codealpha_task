import random

# 5 predefined words
words = ["apple", "python", "tiger", "computer", "planet"]

# Select a random word
word = random.choice(words)

# Store letters guessed by the player
guessed_letters = []

# Maximum incorrect guesses
max_wrong_guesses = 6

# Current incorrect guesses
wrong_guesses = 0

print("================================")
print("        HANGMAN GAME")
print("================================")

while wrong_guesses < max_wrong_guesses:

    # Display the word
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Wrong guesses:", wrong_guesses)
    print("Remaining chances:", max_wrong_guesses - wrong_guesses)

    # Check if the complete word has been guessed
    if "_" not in display_word:
        print("\nCongratulations! You won!")
        print("The word was:", word)
        break

    # Take input from user
    guess = input("Enter a letter: ").lower()

    # Check if input is a single alphabet
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue

    # Check if letter was already guessed
    if guess in guessed_letters:
        print("You already guessed this letter.")
        continue

    # Add guessed letter to the list
    guessed_letters.append(guess)

    # Check whether the letter is present in word
    if guess in word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        wrong_guesses += 1

else:
    print("\nGame Over!")
    print("You used all 6 wrong guesses.")
    print("The correct word was:", word)