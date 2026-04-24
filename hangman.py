import random

words = ["apple", "mango", "grape", "peach", "melon"]
chosen_word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 6

print("Welcome to Hangman Game!")

while wrong_guesses < max_wrong_guesses:
    display_word = ""

    for letter in chosen_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter.")
    elif guess in chosen_word:
        guessed_letters.append(guess)
        print("Correct guess!")
    else:
        guessed_letters.append(guess)
        wrong_guesses += 1
        print("Wrong guess!")
        print("Remaining chances:", max_wrong_guesses - wrong_guesses)

    if all(letter in guessed_letters for letter in chosen_word):
        print("\nCongratulations! You guessed the word:", chosen_word)
        break

if wrong_guesses == max_wrong_guesses:
    print("\nGame Over! The word was:", chosen_word)