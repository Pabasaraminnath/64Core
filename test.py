import bot
import board

move = (6, 4, 4, 4)

print("Pawn move:", bot.get_last(board.board, move))

move = (7, 1, 5, 0)

print("Knight move:", bot.get_last(board.board, move))