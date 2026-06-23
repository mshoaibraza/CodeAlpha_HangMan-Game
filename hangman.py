import random

# List of 5 predefined words
words = ["python", "network", "signal", "mobile", "router"]

# Select a random word
word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_guesses = 6r

print("=== Welcome to Hangman ===")

while incorrect_guesses < max_guesses:
    # Display current progress
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Incorrect guesses left:", max_guesses - incorrect_guesses)

    # Check if word is completely guessed
    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word:", word)
        break

    # Get user input
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check guess
    if guess in word:
        print("Correct!")
    else:
        print("Wrong guess!")
        incorrect_guesses += 1

# Game over if guesses run out
if incorrect_guesses == max_guesses:
    print("\n💀 Game Over!")
    print("The word was:", word)