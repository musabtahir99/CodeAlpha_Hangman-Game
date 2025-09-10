import random

print("Welcome to Hangman Game!")

words = ["iron", "basket", "table", "book", "knife"]
rand_guess = random.choice(words)

guessed_word = ["_"] * len(rand_guess)
guessed_letters = []
attempts = 6

print("Word to guess: ", " ".join(guessed_word))

for turn in range(attempts):
    inp = input("Guess a letter: ").lower()

    if len(inp) != 1 or not inp.isalpha():
        print("Please enter a single valid letter.")
        continue

    if inp in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(inp)
    correct_guess = False

    for j in range(len(rand_guess)):
        if rand_guess[j] == inp:
            guessed_word[j] = inp
            correct_guess = True

    if correct_guess:
        print(f"Correct guess: {inp}")
    else:
        attempts -= 1
        print(f"Wrong guess. Attempts left: {attempts}")

    print("Word so far: ", " ".join(guessed_word))
    print("Guessed letters: ", guessed_letters)

    if "_" not in guessed_word:
        print(f"Congratulations! You guessed the word: {rand_guess}")
        break
else:
    print(f"Game Over! The word was: {rand_guess}")




