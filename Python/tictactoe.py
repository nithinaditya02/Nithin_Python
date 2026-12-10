def print_board(board):
    print("\n")
    for row in board:
        print(" | ".join(row))
        print("-" * 9)


def check_winner(board):
    # Check rows
    for row in board:
        if row[0] == row[1] == row[2] != " ":
            return row[0]

    # Check columns
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != " ":
            return board[0][col]

    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] != " ":
        return board[0][0]

    if board[0][2] == board[1][1] == board[2][0] != " ":
        return board[0][2]

    return None


def tic_tac_toe():
    board = [[" " for _ in range(3)] for _ in range(3)]
    current_player = "X"

    print("Welcome to Tic-Tac-Toe!")
    print("Enter row and column numbers between 1 and 3.")

    while True:
        print_board(board)

        try:
            row = int(input(f"Player {current_player}, enter row: ")) - 1
            col = int(input(f"Player {current_player}, enter column: ")) - 1

            if row not in range(3) or col not in range(3):
                print("Invalid position! Try again.")
                continue

            if board[row][col] != " ":
                print("That position is already occupied! Try again.")
                continue

            board[row][col] = current_player

            winner = check_winner(board)

            if winner:
                print_board(board)
                print(f"Congratulations! Player {winner} wins!")
                break

            if all(cell != " " for r in board for cell in r):
                print_board(board)
                print("It's a draw!")
                break

            current_player = "O" if current_player == "X" else "X"

        except ValueError:
            print("Please enter valid numbers!")


tic_tac_toe()