import bot

test_board = [
    ["k", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", "Q", ".", ".", ".", ".", "."],
    [".", ".", "K", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."]
]

rights = [True] * 6

move = bot.get_move(test_board, "white", rights, None)

print("Bot move:", move)
new_board = bot.make_move(test_board, move)

print("Black in check:", bot.pieces.in_check(new_board, "black"))
print("Black has moves:", bot.pieces.has_move(new_board, "black"))