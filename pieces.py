def pawn_moves(board,row,col,last_pawn = None):
    moves = []

    piece = board[row][col]

    if piece == "P":
        direction = -1 

        if row > 0 and board [row -1][col] == ".":
            moves.append((row -1,col))

            if row == 6 and board[row - 2][col] == ".":
                moves.append((row- 2,col))

        if row == 3 and last_pawn != None:
            if last_pawn[0] ==row and abs(last_pawn[1] - col) == 1:
                if board[last_pawn[0]][last_pawn[1]] == "p":
                    moves.append((row - 1,last_pawn[1]))
    

        if row > 0 and col > 0:
            if board[row - 1][col - 1].islower():
                moves.append((row -1,col -1))
        if row > 0 and col < 7:
            if board[row -1][col + 1].islower():
                moves.append((row -1,col + 1))

    elif piece == "p":
        direction = 1

        if row < 7 and board[row + 1][col] ==".":
            moves.append((row + 1,col))

            if row ==  1 and board[row +2][col]==".":
                moves.append((row + 2,col))

        if row < 7 and col > 0:
            if board[row + 1][col -1].isupper():
                moves.append((row + 1,col - 1))
        if row < 7 and col < 7:
            if board[row + 1][col + 1].isupper():
                moves.append((row + 1,col + 1))

        if row == 4 and last_pawn != None:
            if last_pawn[0] == row and abs(last_pawn[1] - col) == 1:
                if board[last_pawn[0]][last_pawn[1]]=="P":
                    moves.append((row + 1,last_pawn[1]))
    return moves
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

def knight_moves(board,row,col):
    moves=[]

    positions =[
        (-2,-1),(-2,1),
        (2,-1),(2,1),
        (-1,-2),(-1,2),
        (1,-2),(1,2)
    ]
    for r,c in positions:
        new_row = row + r
        new_col=col + c

        if new_row >=0 and new_row < 8 and new_col >= 0 and new_col <8:
            if board[new_row][new_col] == ".":
                moves.append((new_row,new_col))
            elif board[new_row][new_col].isupper() != board[row][col].isupper():
                moves.append((new_row,new_col))
    return moves

def queen_moves(board,row,col):
    moves = rook_moves(board,row,col)
    moves += bishop_moves(board,row,col)

    return moves

def king_moves(board,row,col):
    moves =[]

    positions =[
        (-1,-1),(-1,0),(-1,1),
        (0,-1),(0,1),
        (1,-1),(1,0),(1,1)

    ]
    for r,c in positions:
        new_row = row + r
        new_col = col + c

        if new_row >= 0 and new_row < 8 and new_col >= 0 and new_col< 8:
            if board[new_row][new_col] ==".":
                moves.append((new_row,new_col))
            elif board[new_row][new_col].isupper() != board[row][col].isupper():
                moves.append((new_row,new_col))
    return moves

def attacked(board,row,col,color):
    for r in range(8):
        for c in range(8):
            piece=board[r][c]

            if piece==".":
                continue

            if color == "white" and piece.islower():
                if piece =="p":
                    moves = [(r + 1, c - 1), (r + 1, c + 1)]
                else:
                    moves =[]
                    if piece =="r":
                        moves=rook_moves(board,r,c)
                    if piece =="b":
                        moves=bishop_moves(board,r,c)
                    if piece =="n":
                        moves=knight_moves(board,r,c)
                    if piece =="q":
                        moves= queen_moves(board,r,c)
                    if piece =="k":
                        moves = king_moves(board,r,c)

               
            elif color =="black" and piece.isupper():
                if piece=="P":
                    moves = [(r - 1, c - 1), (r - 1, c + 1)]
                else:
                    moves =[]
                    if piece=="R":
                        moves=rook_moves(board,r,c)
                    if piece=="B":
                        moves =bishop_moves(board,r,c)
                    if piece=="N":
                        moves =knight_moves(board,r,c)
                    if piece=="Q":
                        moves = queen_moves(board,r,c)
                    if piece=="K":
                        moves = king_moves(board,r,c)
            else:
                continue
            if (row,col) in moves:
                return True
    return False

def find_king(board,color):
    king ="K"                
    if color == "black":
        king = "k"
    for r in range(8):
        for c in range(8):
            if board[r][c]== king:
                return(r,c)

def in_check(board,color):
    row,col = find_king(board,color)

    if color =="white":
        return attacked(board,row,col,"white")
    else:
        return attacked(board,row,col,"black")

def legal(board,row,col,color,rights=None,last_pawn = None):
    piece = board[row][col]
    moves = []

    if piece.lower()=="p":
        moves = pawn_moves(board,row,col,last_pawn)
    elif piece.lower() =="r":
        moves = rook_moves(board,row,col)
    elif piece.lower() =="b":
        moves = bishop_moves(board,row,col)
    elif piece.lower() =="n":
        moves = knight_moves(board,row,col)
    elif piece.lower() =="q":
        moves = queen_moves(board,row,col)
    elif piece.lower() =="k":
        moves = king_moves(board,row,col)

        if rights != None:
            if color == "white" and row == 7 and col == 4:
                if not rights[0] and not in_check(board,"white"):
                    if not rights[3] and board [7][5] == "." and board[7][6] ==".":
                        if board[7][7] =="R":
                            if not attacked(board,7,5,"white") and not attacked(board,7,6,"white"):
                              moves.append((7,6))

                    if not rights[2] and board[7][1] == "." and board [7][2] =="." and board[7][3] ==".":
                        if board[7][0] =="R":
                            if not attacked(board,7,3,"white") and not attacked(board,7,2,"white"):
                              moves.append((7,2))

            elif color == "black" and row == 0 and col == 4:
                if not rights[1] and not in_check(board,"black"):
                    if not rights[5] and board[0][5] == "." and board[0][6] == ".":
                        if board[0][7] == "r":
                            if not attacked(board,0,5,"black") and not attacked(board,0,6,"black"):
                              moves.append((0,6))

                    if not rights[4] and board[0][1]== "." and board [0][2] =="." and board[0][3] == ".":
                        if board[0][0] =="r":
                            if not attacked(board,0,3,"black") and not attacked(board,0,2,"black"):
                              moves.append((0,2))


    legal =[]

    for move in moves:
       new_y,new_x = move
       temp = [row[:] for row in board]

       if piece.lower() == "p" and last_pawn !=None:
           if new_x != col and board[new_y][new_x] ==".":
               if new_y == last_pawn[0] -1 or new_y ==last_pawn[0]+1:
                   if new_x ==last_pawn[1]:
                       temp[last_pawn[0]][last_pawn[1]] ="."
       temp[new_y][new_x]=piece
       temp[row][col] ="."

       if not in_check(temp,color):
          legal.append(move)
    return legal

def has_move(board,color,last_pawn =None,rights =None):
    for row in range(8):
        for col in range(8):
            piece = board[row][col]

            if piece ==".":
                continue
            if color == "white" and piece.isupper():
                moves = legal(board,row,col,color,rights,last_pawn)

                if len(moves)>0:
                   return True
            elif color == "black" and piece.islower():
                moves = legal(board,row,col,color,rights,last_pawn)

                if len(moves)> 0:
                    return True

           
    return False

def insufficient(board):
    pieces =[]

    for row in board:
        for piece in row:
            if piece != "."and piece.lower() !="k":
                pieces.append(piece.lower())

    if len(pieces) == 0:
        return True
    if len(pieces) ==1:
        if piece[0] =="b" or pieces[0] =="n":
            return True
    return False












        