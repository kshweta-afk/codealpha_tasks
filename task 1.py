import random

words = ["python", "blockchain", "computer", "program", "developer"]

word = random.choice(words)

guessed_letters = []

incorrect_guesses = 0
max_guesses = 6

print(" Welcome to Hangman!")
print("Guess the word one letter at a time.")
print("You have 6 incorrect guesses.")

while incorrect_guesses < max_guesses:

    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "_"

    print("\nWord:", " ".join(display_word))
    print("Incorrect guesses:", incorrect_guesses, "/", max_guesses)

    if "_" not in display_word:
        print(" Congratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print(" Correct guess!")
    else:
        incorrect_guesses += 1
        print(" Wrong guess!")

if incorrect_guesses == max_guesses:
    print("\n Game Over!")
    print("The word was:", word)
