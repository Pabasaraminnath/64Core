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
            if board[r][col].isupper() != board[row][col].isupper():
                moves.append((r,col))

            break

    for r in range(row +1,8):
        if board[r][col] == ".":
            moves.append((r, col))
        else:
            if board[r][col].isupper() !=board[row][col].isupper():
                moves.append((r,col))
            break

    for c in range(col -1,-1,-1):
        if board[row][c] == ".":
            moves.append((row,c))
        else:
            if board[row][c].isupper() != board[row][col].isupper():
                moves.append((row,c))
            break

    for c in range(col + 1,8):
        if board[row][c] ==".":
            moves.append((row,c))
        else:
            if board[row][c].isupper() != board[row][col].isupper():
                moves.append((row,c))
            break
    return moves

def bishop_moves(board,row,col):
    moves =[]
    for i in range(1,8):
        r = row - i
        c = col -i

        if r < 0 or c < 0:
            break

        if board[r][c] == ".":
            moves.append((r,c))
        else:
            if board[r][c].isupper() != board[row][col].isupper():
                moves.append((r,c))
                break
    for i in range(1,8):
        r = row - i
        c = col + i

        if r < 0 or c > 7:
            break
        if board[r][c]==".":
            moves.append((r,c))
        else:
            if board[r][c].isupper() != board[row][col].isupper():
               moves.append((r,c))
            break

    for i in range(1,8):
        r = row  +i
        c = col + i

        if r > 7 or c > 7:
            break
        if board[r][c] ==".":
            moves.append((r,c))
        else:
            if board[r][c].isupper() != board[row][col].isupper():
                moves.append((r,c))
            break

    for i in range(1,8):
        r = row + i
        c = col - i

        if r > 7 or c < 0:
            break
        if board[r][c]==".":
            moves.append((r,c))
        else:
            if board[r][c].isupper() != board[row][col].isupper():
               moves.append((r,c)) 
            break

    return moves
