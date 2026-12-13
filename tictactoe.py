HUMAN = "X"
AI = "O"
EMPTY = " "

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
    (0, 4, 8), (2, 4, 6),             # diagonals
]

def print_board(board):
    """Show the board; empty cells display their number (1-9)."""
    cells = [c if c != EMPTY else str(i + 1) for i, c in enumerate(board)]
    print()
    for r in range(3):
        print(" " + " | ".join(cells[r * 3:r * 3 + 3]))
        if r < 2:
            print("---+---+---")
    print()


def get_winner(board):
    """Return 'X' or 'O' if someone has won, otherwise None."""
    for a, b, c in WIN_LINES:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None

def is_full(board):
    return EMPTY not in board

def minimax(board, is_ai_turn, depth):
    """
    Return the best score for the current position.
    AI win -> positive, human win -> negative, draw -> 0.
    Depth is used so the AI prefers faster wins and slower losses.
    """
    winner = get_winner(board)
    if winner == AI:
        return 10 - depth
    if winner == HUMAN:
        return depth - 10
    if is_full(board):
        return 0

    if is_ai_turn:
        best = -float("inf")
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = AI
                best = max(best, minimax(board, False, depth + 1))
                board[i] = EMPTY
        return best
    else:
        best = float("inf")
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = HUMAN
                best = min(best, minimax(board, True, depth + 1))
                board[i] = EMPTY
        return best

def best_move(board):
    """Try every empty cell and pick the one with the highest minimax score."""
    best_score = -float("inf")
    move = None
    for i in range(9):
        if board[i] == EMPTY:
            board[i] = AI
            score = minimax(board, False, 1)
            board[i] = EMPTY
            if score > best_score:
                best_score = score
                move = i
    return move

def human_move(board):
    while True:
        choice = input("Your move (1-9): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= 9:
            idx = int(choice) - 1
            if board[idx] == EMPTY:
                board[idx] = HUMAN
                return
            print("That cell is already taken.")
        else:
            print("Please enter a number from 1 to 9.")


def play_game():
    """Play one game. Returns 'X', 'O', or 'draw'."""
    board = [EMPTY] * 9
    ai_turn = input("Do you want to go first? (y/n): ").strip().lower() == "n"

    while True:
        print_board(board)
        if ai_turn:
            print("AI is thinking...")
            board[best_move(board)] = AI
        else:
            human_move(board)

        winner = get_winner(board)
        if winner:
            print_board(board)
            return winner
        if is_full(board):
            print_board(board)
            return "draw"
        ai_turn = not ai_turn


def main():
    scores = {"wins": 0, "losses": 0, "draws": 0}
    print("=== Tic-Tac-Toe: You (X) vs AI (O) ===")

    while True:
        result = play_game()
        if result == HUMAN:
            print("You win!")
            scores["wins"] += 1
        elif result == AI:
            print("AI wins!")
            scores["losses"] += 1
        else:
            print("It's a draw!")
            scores["draws"] += 1

        print(f"Score -> Wins: {scores['wins']} | "
              f"Losses: {scores['losses']} | Draws: {scores['draws']}")

        if input("Play again? (y/n): ").strip().lower() != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()