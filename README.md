\# CodeAlpha\_HangmanGame



A clean, beginner-friendly, text-based \*\*Hangman Game\*\* built using pure \*\*Python\*\*. Developed as part of the \*\*CodeAlpha Python Programming Internship\*\* (Task 1).



\---



\## 📌 Project Description



This project is a classic console-based implementation of the Hangman word-guessing game. The program randomly selects a secret word from a predefined list, and the player attempts to guess it one letter at a time within 6 incorrect attempts. The game features full input validation, real-time display of hidden letters, duplicate guess tracking, and game-ending feedback.



\---



\## ✨ Features



\- \*\*Random Word Selection\*\*: Dynamically picks a target word from a list of predefined words (`python`, `computer`, `programming`, `developer`, `keyboard`) using Python's built-in `random` module.

\- \*\*Hidden Word Display\*\*: Obscures unrevealed letters with underscores (`\_`) and fills in correctly guessed letters in their exact positions.

\- \*\*Robust Input Validation\*\*:

&#x20; - Accepts single alphabetic characters only.

&#x20; - Rejects numbers, special characters, empty inputs, and multi-letter entries.

&#x20; - Prevents duplicate guesses with helpful warnings.

\- \*\*Attempt Tracking\*\*: Allows up to \*\*6 incorrect guesses\*\* before triggering a Game Over screen.

\- \*\*Clean Console Interface\*\*: Clear dividers, state updates, success/error indicators, and ending banners.



\---



\## 🛠️ Technologies Used



\- \*\*Language\*\*: Python 3.x

\- \*\*Modules\*\*: `random` (Python Standard Library — no third-party installation needed)



\---



\## 🎮 How the Game Works



1\. The game selects a hidden word from the internal list.

2\. The user sees blank spaces (`\_ \_ \_ \_ \_`) representing each letter of the hidden word.

3\. The user inputs one letter per turn.

4\. If the letter is in the word, its position(s) are revealed.

5\. If the letter is not in the word, the remaining incorrect attempts counter decreases by 1.

6\. The game ends when:

&#x20;  - \*\*Win\*\*: All letters in the word are correctly guessed.

&#x20;  - \*\*Loss\*\*: The user consumes all 6 allowed incorrect attempts.



\---



\## 🚀 How to Run the Project Locally



\### Prerequisites

\- Python 3.x installed on your computer.



\### Step 1: Clone or Download the Repository

```bash

git clone \[https://github.com/YOUR\_USERNAME/CodeAlpha\_HangmanGame.git](https://github.com/YOUR\_USERNAME/CodeAlpha\_HangmanGame.git)

cd CodeAlpha\_HangmanGame

