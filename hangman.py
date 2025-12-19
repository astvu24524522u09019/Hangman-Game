import random

# 1. Predefined word list
words = ["python", "banana", "orange", "laptop", "coding"]

# 2. Choose random word
secret_word = random.choice(words)

# 3. Variables
guessed_letters = []
wrong_guesses = 0
max_wrong = 6

print(" Welcome to Hangman Game")
print("You have 6 wrong chances\n")

# 4. Game loop
while wrong_guesses < max_wrong:

    # 5. Display current word
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word.strip())
    print("Wrong guesses left:", max_wrong - wrong_guesses)

    # 6. Win check
    if "_" not in display_word:
        print("\n🎉 You WON the game!")
        break

    # 7. User input
    guess = input("Guess a letter: ").lower()

    # 8. Validation
    if len(guess) != 1 or not guess.isalpha():
        print(" Please enter only one letter\n")
        continue

    # 9. Already guessed check
    if guess in guessed_letters:
        print("You already guessed that letter\n")
        continue

    guessed_letters.append(guess)

    # 10. Correct / Wrong check
    if guess not in secret_word:
        wrong_guesses += 1
        print(" Wrong guess\n")
    else:
        print(" Correct guess\n")

# 11. Lose condition
if wrong_guesses == max_wrong:
    print("\n Game Over")
    print("Correct word was:", secret_word)
