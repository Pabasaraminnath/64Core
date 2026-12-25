
import board
import bot

test_board = [["." for col in range(8)] for row in range(8)]

test_board[3][4] = "P"
test_board[3][5] = "p"

move = (3, 4, 2, 5)

new_board = bot.make_move(test_board, move)

print("White pawn:", new_board[2][5])
print("Captured pawn:", new_board[3][5])