import board
import pieces

board.board[1][4] = "."
board.board[0][4] = "k"
board.board[3][4] = "r"

board.board[6][4] = "."

print(pieces.in_check(board.board,"white"))
print(pieces.in_check(board.board,"black"))