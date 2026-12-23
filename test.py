import board
import pieces

board.board[4][4] = "p"

print(pieces.attacked(board.board, 5, 3, "white"))
print(pieces.attacked(board.board, 5, 5, "white"))