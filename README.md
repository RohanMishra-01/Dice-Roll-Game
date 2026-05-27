# Dice Roll Game

A simple command-line based Dice Roll Game built with Python. The user picks a number between 1 and 6, the computer rolls a random number, and the result is decided by whether they match.

---

## Project Structure

    dice-roll-game/
    │
    ├── main.py               # Entry point — runs the main game loop
    ├── result.py             # Logic to compare user and computer choices
    ├── computer_choice.py    # Randomly generates the computer's dice roll
    └── utils.py              # Shared data — list of valid dice numbers (1-6)

---

## Features

- **Dice Roll** — User picks a number and the computer rolls randomly
- **Result Display** — Shows the computer's roll and whether the user won or lost
- **Input Validation** — Rejects numbers outside the 1-6 range

---

## Getting Started

### Prerequisites

- Python 3.x installed on your system

### Installation

1. Clone the repository:

        git clone https://github.com/RohanMishra-01/dice-roll-game.git
        cd dice-roll-game

2. Run the program:

        python main.py

No external dependencies required — pure Python!

---

## Usage

On running `main.py`, you will see:

    --------------------WELCOME TO THE GAME--------------------

    Enter a number between 1-6:

After entering your number, the result is displayed like this:

    Computer's choice is: 4
    You Won!!

    (or)

    Computer's choice is: 2
    You lost, kindly try again!

---

## Game Rules

- Enter any number from 1 to 6
- The computer randomly picks a number from 1 to 6
- If your number matches the computer's number, you win
- If it does not match, you lose
- The game ends after each round

---

## Data Storage

| Variable       | Purpose                          |
|----------------|----------------------------------|
| `possibilities`| List of valid dice values (1-6)  |

---

## Future Improvements

- [ ] Add a replay option instead of exiting after each round
- [ ] Add a score tracker across multiple rounds
- [ ] Add a best-of-5 or custom round mode
- [ ] Show a dice ASCII art for visual effect
- [ ] Build a GUI using Tkinter

---

## Contributing

Contributions are welcome. Feel free to fork the repo and submit a pull request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/YourFeature`)
3. Commit your changes (`git commit -m 'Add some feature'`)
4. Push to the branch (`git push origin feature/YourFeature`)
5. Open a Pull Request

---

## Author

Developed by [Rohan Mishra](https://github.com/RohanMishra-01)
