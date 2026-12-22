def pawn_moves(board,row,col):
    moves = []

    piece = board[row][col]

    if piece == "P":
        direction = -1

        if row > 0 and board [row + direction][col] == ".":
            moves.append((row + direction,col))

def rook_moves(board,row,col):
    moves = []

    for r in range(row -1,-1,-1):
        if board[r][col] == ".":
            moves.append((r,col))
        else:
            if board[r][col].isupper() != board[row][row].isupper():
                moves.append((r,col))

            break

        for r in range(row +1,8):
            if board[r][col] == ".":
                moves.append((row, col))
            else:
                if board[row][c].isupper() !=board[row][col].isupper():
                    moves.append((row,col))
                break

    for c in range(col + 1,8):
        if board[row][c] ==".":
            moves.append((row,c))
        else:
            if board[row][c].isupper() != board[row][col].isupper():
                moves.append((row,c))
            break
    return moves