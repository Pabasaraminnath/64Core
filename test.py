import bot
import board
import pieces

moves = bot.get_moves(board.board, "white", [False] * 6, None)

print("Legal moves:", len(moves))
print("Bot move:", bot.get_move(board.board, "white", [False] * 6, None))
