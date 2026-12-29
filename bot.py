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

    new_board = make_move(board,move)

    if color =="white":
        enemy ="black"
    else:
        enemy ="white"
   
    if pieces.attacked(new_board,new_row,new_col,color):
       if not pieces.attacked(new_board,new_row,new_col,enemy):
         score -= get_value(piece)

    if new_row in [3,4] and new_col in [3,4]:
        score += 1

    if piece.lower() =="n" or piece.lower() =="b":
        if color == "white" and row == 7:
            score += 1
        elif color =="black" and row == 0:
            score += 1
    if piece.lower() =="k" and abs(col - new_col) == 2:
        score += 3

    if not pieces.has_move(new_board,enemy):
        if pieces.in_check(new_board,enemy):
            score += 1000

    return score

def pawn_score(board):
    score = 0

    for col in range(8):
        white = 0
        black = 0

        for row in range(8):
            if board[row][col] =="P":
                white += 1
            elif board[row][col] =="p":
                black += 1

        if white > 1:
            score -= 1


        if black > 1:
            score += 1

        if white > 0:
            left = col >0 and any(board[row][col -1] =="P" for row in range (8))
            right = col < 7 and any(board[row][col + 1]=="P" for row in range(8))

            if not left and not right:
                score -= 1

        if black > 0:
            left = col > 0 and any(board[row][col - 1] =="p" for row in range(8))
            right = col< 7 and any(board[row][col + 1] =="p" for row in range(8))

            if not left and not right:
                score += 1
    return score

def passed_pawn(board):
    score = 0

    for row in range(8):
        for col in range(8):
            piece = board[row][col]

            if piece =="P":
                passed =True

                for r in range(row):
                    for c in range(max(0,col - 1),min(8,col + 2)):
                        if board[r][c] =="p":
                            passed = False

                if passed:
                    score += (6 - row)
            elif piece =="p":
                passed = True

                for r in range(row +1,8):
                    for c in range(max(0,col -1),min(8,col+2)):
                        if board[r][c] =="P":
                            passed = False

                if passed:
                    score -=(row -1)
    return score

def mobility(board):
    white_moves =len(get_moves(board,"white",None,None))
    black_moves = len(get_moves(board,"black",None,None))

    return (white_moves - black_moves) * 0.1

def rook_score(board):
    score = 0

    for col in range(8):
        white_pawn =False
        black_pawn =False

        for row in range(8):
            if board[row][col] =="P":
                white_pawn = True
            elif board[row][col] =="p":
                black_pawn=True

        for row in range(8):
            piece =board[row][col]

            if piece =="R":
                if not white_pawn and not black_pawn:
                    score += 2
                elif not white_pawn:
                    score += 1

            elif piece =='r':
                if not white_pawn and not black_pawn:
                    score -=2
                elif not black_pawn:
                    score -= 1
    return score

def rook_rank(board):
    score = 0

    for row in range(8):
        for col in range(8):
            piece = board[row][col]

            if piece =="R" and row == 1:
                score += 2
            elif piece =="r" and row ==6:
                score -= 2
    return score
                        
def evaluate(board):
    score = 0
    white_castled = False
    black_castled =False

    for row in range(8):
        for col in range(8):
            piece=board[row][col]

            if piece == ".":
                continue

            if piece =="K" and col ==6 and row == 7:
                white_castled = True

            if piece =="k" and col == 6 and row ==0:
                black_castled = True

            if piece.isupper():
                score += get_value(piece)
            else:
                score -= get_value(piece)

            if(row,col) in [(3,3),(3,4),(4,3),(4,4)]:
                if piece.lower()in["p","n","b"]:
                    if piece.isupper():
                        score += 1
                    else:
                        score -= 1
            if piece.lower() in ["n","b"]:
                if piece.isupper() and row !=7:
                    score += 1
                elif piece.islower() and row != 0:
                    score -= 1

    white_king = pieces.find_king(board,"white")
    black_king = pieces.find_king(board,"black")

    if white_king and pieces.attacked(board,white_king[0],white_king[1],"white"):
        score -= 5
    if black_king and pieces.attacked(board,black_king[0],black_king[1],"black"):
        score += 5

    if white_castled:
        score += 5
    if black_castled:
        score -=5

    score += pawn_score(board)
    score += passed_pawn(board)
    score += rook_score(board)
    score += rook_rank(board)
    return score

def search(board,color,rights,last_pawn,alpha,beta,depth):
    if depth == 0:
        return evaluate(board)

    check = pieces.in_check(board,color)
    if color =="white":
        high = -99999

        if not check:
            high = evaluate(board)
            if high >= beta:
                return high

            if high > alpha:
                alpha = high

    else:
        high = 99999

        if not check:
            high = evaluate(board)

            if high <= alpha:
                return high
            if high < beta:
                beta = high

    moves = get_moves(board,color,rights,last_pawn)

    captures =[]
    other =[]

    for move in moves:
        piece = board[move[0]][move[1]]
        captured = board[move[2]][move[3]]

        if piece.lower() =="p" and move[2] in [0,7]:
            captures.append((10,move))

        elif captured != ".":
            captures.append((get_value(captured),move))

        elif piece.lower() == "k" and abs(move[1] - move[3]) == 2:
            captures.append((1,move))

        else:
            new_board = make_move(board,move)

            if pieces.in_check(new_board,"black" if color == "white" else "white"):
                captures.append((2,move))
            else:
                other.append(move)

    for i in range(len(captures)):
        for j in range(i + 1,len(captures)):
            if captures[i][0] < captures[j][0]:
                captures[i],captures[j] = captures[j],captures[i]

    moves =[]

    for item in captures:
        moves.append(item[1])
    
    moves += other

    if len(moves) == 0:
        if check:
            if color =="white":
                return -10000
            return 10000
        return 0

    for move in moves:
        piece = board[move[0]][move[1]]
        captured = board[move[2]][move[3]]

        if not check:
            if captured == "." and not(
                piece.lower()=="p" and move[1] != move[3]
            ) and not(
                piece.lower() =="p" and move[2] in [0,7]
            ):
                continue
        new_board = make_move(board,move)
        new_rights = update_rights(board,move,rights)
        new_last = get_last(board,move)

        if color =="white":
            score = search(
                new_board,"black",new_rights,new_last,alpha,beta,depth - 1
                
            )

            if score > high:
                high = score

            if high > alpha:
                alpha = high
        else:
            score = search(
                
                new_board,"white",new_rights,new_last,alpha,beta,depth -1
            )
            if score < high:
                high = score

            if high < beta:
                beta = high

        if beta <= alpha:
            break

    return high

def minimax(board,color,rights,last_pawn,depth,alpha,beta):
    if depth == 0:
        return search(board,color,rights,last_pawn,alpha,beta,2)
      
    moves = get_moves(board,color,rights,last_pawn)

    captures =[]
    other =[]

    for move in moves:
       captured = board[move[2]][move[3]]
       piece = board[move[0]][move[1]]

       if piece.lower() =="p" and move[2] in [0,7]:
           captures.append((10,move))
           
       elif captured != ".":
           captures.append((get_value(captured),move))

       elif piece.lower() =="k" and abs(move[1] - move[3]) == 2:
           captures.append((1,move))
           
       else:
           new_board = make_move(board,move)

           if pieces.in_check(new_board,"black" if color == "white" else "white"):
               captures.append((2,move))
           else:
               other.append(move)

    for i in range(len(captures)):
        for j in range(i + 1,len(captures)):
          if captures[i][0] < captures[j][0]:
              captures[i],captures[j] = captures[j],captures[i]

    moves = []

    for item in captures:
        moves.append(item[1])

    moves += other


    if len(moves) == 0:
        if pieces.in_check(board,color):
            if color =="white":
                return -10000
            return 10000
        return 0
    if color == "white":
        high =- 99999

        for move in moves:
            new_board = make_move(board,move)
            new_rights=update_rights(board,move,rights)
            new_last =get_last(board,move)

            score = minimax(new_board,"black",new_rights,new_last,depth -1,alpha,beta)

            if score > high:
                high = score
            if high > alpha:
                alpha = high
            if beta <= alpha:
                break
    else:
        high = 99999


        for move in moves:
            new_board=make_move(board,move)
            new_rights =update_rights(board,move,rights)
            new_last =get_last(board,move)

            score = minimax(new_board,"white",new_rights,new_last,depth -1,alpha,beta)

            if score < high:
                high = score
        
            if high < beta:
                beta = high

            if beta <= alpha:
                break

    return high

def get_replay(board,color,rights,last_pawn):
    if color =="white":
        enemy ="black"
    else:
        enemy ="white"
    moves = get_moves(board,enemy,rights,last_pawn)

    if len(moves) ==0:
        if pieces.in_check(board,enemy):
            return 1000
        return
    high = -999

    for move in moves:
       score=get_score(board,move,enemy)
       new_board = make_move(board,move)
       new_rights = update_rights(board,move,rights)
       new_last=get_last(board,move)

       if not pieces.has_move(new_board,color,new_last,new_rights):
           if pieces.in_check(new_board,color):
               return 1000

       if color =="white":
           next_moves=get_moves(new_board,"white",new_rights,new_last)
       else:
           next_moves = get_moves(new_board,"black",new_rights,new_last)

       high_next =-999
       for next_move in next_moves:
           next_score = get_score(new_board,next_move,color)

           if next_score > high_next:
               high_next = next_score

       if len(next_moves)>0:
           score -= high_next
       if score > high:
           high = score
       
    return high
   
def get_move(board,color,rights,last_pawn,difficulty):
    moves = get_moves(board,color,rights,last_pawn)

    if len(moves) == 0:
        return None


    best =[]
    if color == "white":
        high = float("-inf")
    else:
        high = float("inf")

    alpha = float("-inf")
    beta = float("inf")

    if difficulty == "easy":
        depth = 1
    elif difficulty == "medium":
        depth = 2
    else:
        depth = 3

    for move in moves:
        

        new_board=make_move(board,move)
        new_rights = update_rights(board,move,rights)
        new_last=get_last(board,move)

        if color =="white":
            enemy ="black"
        else:
            enemy="white"
        score = minimax(new_board,enemy,new_rights,new_last,depth,alpha,beta)

        if color =="white":
            
            if score > high:
                high = score
                best = [move]
            elif score == high:
                best.append(move)

            if high > alpha:
                alpha = high
        else:
            if score < high:
                high = score
                best =[move]
            elif score == high:
                best.append(move)

            if high < beta:
                beta = high


    return random.choice(best)

def rate_move(before,after,color,rights,last_pawn,move):
    moves = get_moves(before,color,rights,last_pawn)
  

    if color == "white":
        best = float("-inf")
    else:
        best = float("inf")

    played = evaluate(after)

    for option in moves:
        new_board = make_move(before,option)
        new_rights = update_rights(before,option,rights)
        new_last = get_last(before,option)

        if color == "white":
            enemy = "black"
        else:
            enemy = "white"

        score = minimax(
            new_board,enemy,new_rights,new_last,1,float("-inf"),float("inf")
        )
        if color == "white":
            if score > best:
                best = score
        else:
            if score < best:
                best = score

        if option == move:
            played = score

    if played == None:
        return "Good"

    if color == "white":
        change = best - played
    else:
        change = played - best

    if change <= 0:
        return "Best"
    elif change <=0.3:
        return"Good"
    elif change <= 0.8:
        return "Inaccuracy"
    elif change <= 1.5:
        return "Mistake"
    else:
        return "Blunder"

def copy_board(board):
    new_board=[]
    for row in board:         
        new_board.append(row.copy())

    return new_board    

def make_move(board,move):
    row,col,new_row,new_col = move
    new_board = copy_board(board)

    piece = new_board[row][col]
    new_board[new_row][new_col] = piece
    new_board[row][col] ="."

    if piece.lower() =="p" and col != new_col:
        if board[new_row][new_col] == ".":
            new_board[row][new_col] ="."

    if piece == "P" and new_row==0:
        new_board[new_row][new_col]="Q"
    elif piece =="p" and new_row ==7:
        new_board[new_row][new_col] ="q"

    if piece.lower()=="k" and abs(col - new_col) == 2:
        if new_col > col:
            new_board[new_row][5] = new_board[new_row][7]
            new_board[new_row][7] ="."
        else:
            new_board[new_row][3]=new_board[new_row][0]
            new_board[new_row][0] ="."

    return new_board 

def update_rights(board,move,rights):
    row,col,new_row,new_col = move
    rights = rights.copy()

    piece=board[row][col]

    if piece =="K":
        rights[0] =True
    elif piece =="k":
        rights[1] =True

    if piece =="R" and row ==7:
        if col == 0:
            rights[2] = True
        elif col ==7:
            rights[3] =True
    elif piece =="r" and row ==0:
        if col ==0:
            rights[4] =True
        elif col == 7:
            rights[5] =True

    captured=board[new_row][new_col]

    if captured == "R" and new_row == 7:
        if new_col ==0:
            rights[2] =True
        elif new_col==7:
            rights[3] =True

    elif captured =="r" and new_row == 0:
        if new_col==0:
            rights[4] = True
        elif new_col ==7:
            rights[5] = True

    return rights

def get_last(board,move):
    row,col,new_row,new_col =move
    piece = board[row][col]

    if piece.lower() == "p" and abs(row - new_row) == 2:
        return(new_row,new_col)

    return None 

