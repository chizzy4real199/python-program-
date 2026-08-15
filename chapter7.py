class TicTacToe:
    def __init__(self):
        self.board = [[" " for _ in range(3)] for _ in range(3)]

    def display(self):
        for row in self.board:
            print(" | ".join(row))
            print("-" * 9)

    def move(self, row, col, player):
        if self.board[row][col] == " ":
            self.board[row][col] = player
            return True
        return False

    def winner(self, player):
        # Rows
        for row in self.board:
            if all(cell == player for cell in row):
                return True

        # Columns
        for col in range(3):
            if all(self.board[row][col] == player for row in range(3)):
                return True

        # Diagonals
        if all(self.board[i][i] == player for i in range(3)):
            return True

        if all(self.board[i][2-i] == player for i in range(3)):
            return True

        return False

    def draw(self):
        return all(cell != " " for row in self.board for cell in row)


# Driver Program
game = TicTacToe()

moves = [
    (0,0,"X"),
    (1,1,"O"),
    (0,1,"X"),
    (2,2,"O"),
    (0,2,"X")
]

for row, col, player in moves:
    game.move(row, col, player)

game.display()

if game.winner("X"):
    print("Player X Wins!")
elif game.winner("O"):
    print("Player O Wins!")
elif game.draw():
    print("Game Draw!")
else:
    print("Game Continues")