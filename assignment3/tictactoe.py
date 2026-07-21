class TictactoeException(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self, message)


class Board:
    valid_moves = [
        "upper left",
        "upper center",
        "upper right",
        "middle left",
        "center",
        "middle right",
        "lower left",
        "lower center",
        "lower right",
    ]

    def __init__(self):
        # Initialize a 3x3 grid filled with spaces
        self.board_array = [[" " for _ in range(3)] for _ in range(3)]
        self.turn = "X"
        self.last_move = None

    def __str__(self):
        # Format the board_array into a visually appealing string
        rows = []
        for i in range(3):
            # Join cells in the row with pipes
            row_str = f" {self.board_array[i][0]} | {self.board_array[i][1]} | {self.board_array[i][2]} "
            rows.append(row_str)
            # Add horizontal dividers between rows
            if i < 2:
                rows.append("---+---+---")
        return "\n".join(rows)

    def move(self, move_string):
        if move_string not in self.valid_moves:
            raise TictactoeException("That's not a valid move.")

        # find the index and calculate coordinates
        move_index = self.valid_moves.index(move_string)
        row = (
            move_index // 3
        )  # Integer Division: which "chunk" of three the index belongs to (the row).
        col = (
            move_index % 3
        )  # Modulo: the remainder, which represents the position within that chunk (the column).

        if self.board_array[row][col] != " ":
            raise TictactoeException("That sport is taken.")

        self.board_array[row][col] = self.turn
        self.last_move = (row, col)
        self.turn = "O" if self.turn == "X" else "X"

    def whats_next(self):
        # Check rows
        for row in self.board_array:
            if row[0] == row[1] == row[2] != " ":
                return (True, f"{row[0]} has won")

        # Check columns
        for col in range(3):
            if (
                self.board_array[0][col]
                == self.board_array[1][col]
                == self.board_array[2][col]
                != " "
            ):
                return (True, f"{self.board_array[0][col]} has won")

        # Check diagonals
        if (
            self.board_array[0][0]
            == self.board_array[1][1]
            == self.board_array[2][2]
            != " "
        ):
            return (True, f"{self.board_array[1][1]} has won")
        if (
            self.board_array[0][2]
            == self.board_array[1][1]
            == self.board_array[2][0]
            != " "
        ):
            return (True, f"{self.board_array[1][1]} has won")

        # Tie Check
        if all(cell != " " for row in self.board_array for cell in row):
            return (True, "Cat's Game")

        # No winner and board not full: Return whose turn it is
        return (False, f"{self.turn}'s turn")


def main():
    board = Board()
    print("Welcome to Tic-Tac-Toe!")
    print(f"Valid moves are: {', '.join(Board.valid_moves)}")

    while True:
        print(f"\n{board}")

        game_over, status = board.whats_next()
        if game_over:
            print(f"\nGame Over: {status}")
            break

        user_move = input(f"\n{status}. Enter your move: ").lower().strip()

        try:
            board.move(user_move)
        except TictactoeException as e:
            print(f"Error: {e.message}")


if __name__ == "__main__":
    main()
