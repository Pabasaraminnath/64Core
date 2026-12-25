import random
import pieces

def get_moves(board,color,rights,last_pawn):
    moves =[]

    for row in range(8):
        for col in range(8):
            piece=board[row][col]

            if piece==".":
                continue

            if color =="white" and piece.isupper():
              legal =pieces.legal(board,row,col,color,rights,last_pawn)

            elif color == "black" and piece.islower():
                legal = pieces.legal(board,row,col,color,rights,last_pawn)

            else:
                continue

            for move in legal:
                moves.append((row,col,move[0],move[1]))
    return moves

def get_value(piece):
    values={
        "p": 1,
        "n": 3,
        "b":3,
        "r":5,
        "q":9,
        "k":100
    }
    return values[piece.lower()]

def get_score(board,move,color):
    row,col,new_row,new_col=move
    score=0
    piece=board[row][col]
    captured = board[new_row][new_col]

    if captured != ".":
        score += get_value(captured)

    new_board=copy_board(board)
    new_board[new_row][new_col] = piece
    new_board[row][col] ="."

    if color =="white":
        enemy ="black"
    else:
        enemy ="white"
   
    if pieces.attacked(new_board,new_row,new_col,color):
       score -= get_value(piece)

    return score

def get_replay(board,color,rights,last_pawn):
    if color =="white":
        enemy ="black"
    else:
        enemy ="white"
    moves = get_moves(board,enemy,rights,last_pawn)

    if len(moves) ==0:
        return 0
    high =0

    for move in moves:
       score=get_score(board,move,enemy)

       if score > high:
           high = score

    return high

   

def get_move(board,color,rights,last_pawn):
    moves = get_moves(board,color,rights,last_pawn)

    if len(moves) == 0:
        return None

    best =[]
    high = -1

    for move in moves:
        new_board = copy_board(board)

        row,col,new_row,new_col=move
        new_board[new_row][new_col]=new_board[row][col]
        new_board[row][col] ="."

        if color =="white":
            enemy="black"
        else:
            enemy="white"

        reply=get_replay(new_board,color,rights,last_pawn)
        score=get_score(board,move,color) - reply

        if score > high:
            high = score
            best =[move]
        elif score == high:
            best.append(move)


    return random.choice(best)

def copy_board(board):
    new_board=[]
    for row in board:
        new_board.append(row.copy())

    return new_board