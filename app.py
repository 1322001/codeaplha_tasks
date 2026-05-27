import random

def play_hangman():
    # 1. Predefined list of 5 words
    words = ["python", "coding", "alpha", "script", "logic"]
    target_word = random.choice(words)
    guessed_letters = []
    attempts_remaining = 6 # 2. Limit incorrect guesses to 6

    print("--- Welcome to CodeAlpha Hangman ---")

    # 3. Game Loop using while, if-else, and lists
    while attempts_remaining > 0:
        # Display the current state of the word
        display_word = ""
        for letter in target_word:
            if letter in guessed_letters:
                display_word += letter
            else:
                display_word += "_"
        
        print(f"\nWord: {display_word}")
        print(f"Attempts remaining: {attempts_remaining}")
        print(f"Guessed so far: {', '.join(guessed_letters)}")

        if "_" not in display_word:
            print("Congratulations! You guessed the word!")
            break

        # 4. Basic console input
        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.append(guess)

        if guess not in target_word:
            attempts_remaining -= 1
            print(f"Wrong! '{guess}' is not in the word.")
        else:
            print(f"Good job! '{guess}' is in the word.")

    if attempts_remaining == 0:
        print(f"\nGame Over! The word was: {target_word}")

if __name__ == "__main__":
    play_hangman()