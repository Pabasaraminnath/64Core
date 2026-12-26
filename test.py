import bot
import time
test_board = [
    [".",".",".",".",".",".",".","k"],
    ["P",".",".",".",".",".",".","."],
    [".",".",".",".",".",".",".","."],
    [".",".",".",".",".",".",".","."],
    [".",".",".",".",".",".",".","."],
    [".",".",".",".",".",".",".","."],
    [".",".",".",".",".",".",".","."],
    ["K",".",".",".",".",".",".","."]
]

rights = [True] * 6

start = time.time()
print("Pawn moves:", bot.pieces.pawn_moves(test_board,1,0,None))
print("Legal moves:", bot.get_moves(test_board, "white", rights, None))
move = bot.get_move(test_board, "white", rights, None)

end = time.time()

print("Bot move:", move)
print("Time taken:", round(end - start, 2), "seconds")