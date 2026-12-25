
import board
import bot

test_board = [["." for col in range(8)] for row in range(8)]

test_board[7][4] = "K"
test_board[7][7] = "R"

move = (7, 4, 7, 6)

new_board = bot.make_move(test_board, move)

print("King:", new_board[7][6])
print("Rook:", new_board[7][5])
print("Old rook position:", new_board[7][7])

