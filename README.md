
# AI Tic-Tac-Toe using Minimax Algorithm

A command-line Tic-Tac-Toe game developed using Python, where a human player competes against an AI opponent.

The AI uses the Minimax algorithm to evaluate possible moves and select the best available move.

## Features

- Human vs AI gameplay.
- AI decision-making using the Minimax algorithm.
- Checks winning and draw conditions.
- Validates player input.
- Displays the game board in the terminal.
- Tracks wins, losses, and draws.
- Supports multiple rounds through a replay option.

## How the AI Works

The AI uses the Minimax algorithm:

1. Evaluates all available moves.
2. Simulates possible future game states.
3. Assigns scores to winning, losing, and drawn positions.
4. Selects the move with the highest possible score.
5. Uses depth to prefer faster wins and delay losses.

## Technologies Used

- Python 3
- Minimax algorithm
- Recursion
- Basic game logic

## How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/tanujadhav07/ai-tic-tac-toe.git
   ```

2. Navigate to the project folder:

   ```bash
   cd ai-tic-tac-toe
   ```

3. Run the game:

   ```bash
   python tictactoe.py
   ```

4. Choose whether you want to play first.
5. Enter a number from 1 to 9 to make your move.

## Game Instructions

The board contains nine positions:

```text
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9
```

- You play as `X`.
- The AI plays as `O`.
- Enter the position number to place your mark.
- The first player to get three marks in a row, column, or diagonal wins.

## Learning Outcomes

- Understanding recursion.
- Implementing the Minimax algorithm.
- Evaluating game states.
- Applying decision-making algorithms.
- Handling user input and game conditions.

## Future Improvements

- Develop a graphical user interface.
- Add difficulty levels.
- Improve the game interface.
