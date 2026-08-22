import random

def display_banner():
    """Displays the title banner for the Hangman game."""
    print("=" * 40)
    print("           HANGMAN GAME")
    print("=" * 40)

def get_valid_guess(guessed_letters):
    """
    Prompts the user for a single alphabetic letter and validates it.
    Prevents numbers, symbols, multiple characters, or repeated guesses.
    """
    while True:
        user_input = input("Enter a letter: ").strip().lower()

        # Validation: Check if input is a single character
        if len(user_input) != 1:
            print("❌ Invalid input! Please enter only a single letter.\n")
            continue

        # Validation: Check if input is an alphabetic character
        if not user_input.isalpha():
            print("❌ Invalid input! Numbers, symbols, and spaces are not allowed.\n")
            continue

        # Validation: Check if letter has already been guessed
        if user_input in guessed_letters:
            print(f"⚠️ You already guessed the letter '{user_input}'. Try a different one!\n")
            continue

        return user_input

def play_hangman():
    """Main function containing the core game logic for Hangman."""
    # List of 5 pre-defined words
    word_list = ["python", "computer", "programming", "developer", "keyboard"]

    # Randomly select one word from the list
    secret_word = random.choice(word_list)

    # Track guessed letters and wrong attempts
    guessed_letters = []
    incorrect_guesses = 0
    max_incorrect_guesses = 6

    display_banner()
    print("Welcome to Hangman! Guess the word before you run out of attempts.\n")

    # Main game loop
    while incorrect_guesses < max_incorrect_guesses:
        # Create display string for hidden/revealed word
        displayed_word = []
        for letter in secret_word:
            if letter in guessed_letters:
                displayed_word.append(letter)
            else:
                displayed_word.append("_")

        current_display = " ".join(displayed_word)

        # Check Win Condition: No underscores left in word
        if "_" not in displayed_word:
            print("-" * 40)
            print(f"🎉 CONGRATULATIONS! You guessed the word: '{secret_word.upper()}'!")
            print("-" * 40)
            break

        # Display current game status
        print(f"Word: {current_display}")
        print(f"Guessed Letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")
        print(f"Incorrect Guesses Left: {max_incorrect_guesses - incorrect_guesses}")
        print("-" * 40)

        # Get a valid letter from the player
        guess = get_valid_guess(guessed_letters)
        guessed_letters.append(guess)

        # Check if guess is correct or incorrect
        if guess in secret_word:
            print(f"✅ Good job! '{guess}' is in the word.\n")
        else:
            incorrect_guesses += 1
            print(f"❌ Sorry, '{guess}' is not in the word.\n")

    # Game Over Condition: Reached maximum allowed wrong guesses
    if incorrect_guesses == max_incorrect_guesses:
        print("=" * 40)
        print("💥 GAME OVER! You ran out of attempts.")
        print(f"The secret word was: '{secret_word.upper()}'")
        print("=" * 40)

if __name__ == "__main__":
    play_hangman()