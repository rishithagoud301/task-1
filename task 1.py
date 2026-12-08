import random

words = ["python", "computer", "student", "program", "keyboard"]
secret = random.choice(words)
guessed = []
wrong_guesses = 0
max_wrong = 6

print("=== HANGMAN GAME ===")
print("Guess the word one letter at a time.")
print("You have 6 incorrect guesses.")

while wrong_guesses < max_wrong:
    display = ""
    for letter in secret:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "
    print("\nWord:", display.strip())
    print("Incorrect guesses:", wrong_guesses, "/", max_wrong)

    if all(letter in guessed for letter in secret):
        print("Congratulations! You guessed the word:", secret)
        break

    guess = input("Enter one letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue
    if guess in guessed:
        print("You already guessed that letter.")
        continue

    guessed.append(guess)

    if guess in secret:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")

if wrong_guesses == max_wrong:
    print("\nGame over! The word was:", secret)