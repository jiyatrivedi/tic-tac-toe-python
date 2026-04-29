# Tic-Tac-Toe Game (2-player)
def print_board(board):
    print("\n")
    print("   1   2   3")
    for idx, row in enumerate(board):
        print(f"{idx + 1}  {' | '.join(row)}")
        if idx < 2:
            print("  ---+---+---")
    print("\n")


def check_win(board, player):
    # Check rows, columns, and diagonals
    for row in board:
        if all(cell == player for cell in row):
            return True

    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True

    if all(board[i][i] == player for i in range(3)) or \
       all(board[i][2 - i] == player for i in range(3)):
        return True

    return False


def is_draw(board):
    return all(cell != ' ' for row in board for cell in row)


def tic_tac_toe():
    board = [[' ' for _ in range(3)] for _ in range(3)]
    current_player = 'X'
    game_over = False

    print("Welcome to Tic-Tac-Toe!")
    print_board(board)

    while not game_over:
        try:
            row = int(input(f"Player {current_player}, enter row (1-3): ")) - 1
            col = int(input(f"Player {current_player}, enter column (1-3): ")) - 1

            if row not in range(3) or col not in range(3):
                print("Invalid position. Try again.")
                continue

            if board[row][col] != ' ':
                print("Cell already taken. Try again.")
                continue

            board[row][col] = current_player
            print_board(board)

            if check_win(board, current_player):
                print(f"🎉 Player {current_player} wins!")
                game_over = True
            elif is_draw(board):
                print("It's a draw!")
                game_over = True
            else:
                current_player = 'O' if current_player == 'X' else 'X'
        except ValueError:
            print("Please enter a valid number (1-3).")



# Run the game
if __name__ == "__main__":
    while True:
        tic_tac_toe()

        play_again = input("Play again? (y/n): ").lower()
        if play_again != 'y':
            print("Thanks for playing!")
            break


