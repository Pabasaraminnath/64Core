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

def get_move(board,color,rights,last_pawn):
    moves = get_moves(board,color,rights,last_pawn)

    if len(moves) == 0:
        return None
    return random.choice(moves)