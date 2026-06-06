import random


WORDS = [
    "python", "hangman", "intern", "coding", "program",
    "computer", "keyboard", "function", "variable", "developer",
    "software", "internet", "project", "student", "college",
    "science", "database", "algorithm", "terminal", "package",
    "module", "server", "browser", "network", "website",
    "application", "condition", "looping", "string", "integer",
    "dictionary", "learning", "practice", "challenge", "solution",
    "success", "future", "career", "training", "certificate",
]

MAX_LIVES = 6


def show_word(secret_word, guessed_letters):
    display = []

    for letter in secret_word:
        if letter in guessed_letters:
            display.append(letter)
        else:
            display.append("_")

    return " ".join(display)


def get_one_letter(guessed_letters):
    while True:
        guess = input("Enter only one letter: ").lower().strip()

        if len(guess) != 1:
            print("Invalid input. Please type exactly one letter.\n")
            continue

        if not guess.isalpha():
            print("Invalid input. Please type an alphabet letter only.\n")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try another one.\n")
            continue

        return guess


def play_round():
    secret_word = random.choice(WORDS)
    hint_letter = random.choice(secret_word)
    guessed_letters = {hint_letter}
    lives = MAX_LIVES

    print("\nNew Hangman Round!")
    print("Guess the word one letter at a time.")
    print("Hint letter:", hint_letter)
    print(f"You have {MAX_LIVES} lives.\n")

    while lives > 0:
        print("Word:", show_word(secret_word, guessed_letters))
        print("Guessed letters:", ", ".join(sorted(guessed_letters)) if guessed_letters else "None")
        print("Lives left:", lives)

        guess = get_one_letter(guessed_letters)
        guessed_letters.add(guess)

        if guess in secret_word:
            print("Good guess!\n")
        else:
            lives -= 1
            print("Wrong guess! You lost one life.\n")

        if all(letter in guessed_letters for letter in secret_word):
            print("Word:", show_word(secret_word, guessed_letters))
            print("Congratulations! You guessed the word:", secret_word)
            return

    print("Game over! The word was:", secret_word)


def play_hangman():
    print("Welcome to Hangman!")

    while True:
        play_round()

        again = input("\nDo you want to play again? (yes/no): ").lower().strip()

        if again not in ["yes", "y"]:
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    play_hangman()