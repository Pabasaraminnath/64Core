import pygame
import board
import pieces
import bot
import time

pygame.init()

screen = pygame.display.set_mode((820,640))
pygame.display.set_caption("64Core")

light = pygame.image.load("png/tile_light.png")
dark = pygame.image.load("png/tile_dark.png")


light =pygame.transform.scale(light,(80,80))
dark = pygame.transform.scale(dark,(80,80))

images={
     "K":"white_king",
     "Q":"white_queen",
     "R":"white_rook",
     "B":"white_bishop",
      "N":"white_knight",
      "P":"white_pawn",
      "k":"black_king",
      "q":"black_queen",
      "r":"black_rook",
      "b":"black_bishop",
      "n":"black_knight",
       "p":"black_pawn"
}

for piece in images:
    images[piece]=pygame.image.load("png/"+ images[piece]+".png")
    images[piece]=pygame.transform.scale(images[piece],(70,70))

selected = None
moves =[]
history =[]
white_captured =[]
black_captured =[] 
ratings =[] 
game_states =[[row[:] for row in board.board]]
replay_index = 0
analysis_mode = False
turn ="white"
positions = []
half_moves = 0
last_pawn = None
white_king = False
black_king = False
white_left_rook = False
white_right_rook = False
black_left_rook = False
black_right_rook = False

rights =[
    white_king,
    black_king,
    white_left_rook,
    white_right_rook,
    black_left_rook,
    black_right_rook

]
game_over = False
game_mode = None
difficulty = None
promote = False
time_control = None
clock_time = 0
white_time = 0
black_time = 0
last_time = time.time()
pos = None
choices =["Q","R","B","N"]
message =""
selected_color = (255,255,0)

running = True
mode_font = pygame.font.SysFont(None,45)

def get_position():
    return(
        tuple(tuple(row) for row in board.board),
        turn,
        white_king,
        black_king,
        white_left_rook,
        white_right_rook,
        black_left_rook,
        black_right_rook,
        last_pawn
    )
positions.append(get_position())


if positions.count(get_position()) >=3:
    game_over= True
    message="Draw by threefold Repetition"

def draw_menu():
    screen.fill((40,40,40))

    title = mode_font.render("64Core",True,(255,255,255))
    screen.blit(title,(260,140))

    pvp = mode_font.render("Player vs Player",True,(255,255,255))
    bot = mode_font.render("Player vs Bot",True,(255,255,255))

    pygame.draw.rect(screen,(80,80,80),(150,250,340,65))
    pygame.draw.rect(screen,(80,80,80),(150,350,340,65))

    screen.blit(pvp,(175,265))
    screen.blit(bot,(190,365))

def draw_difficulty():
    screen.fill((40,40,40))

    title = mode_font.render("Choose Difficulty",True,(255,255,255))
    screen.blit(title,(165,140))

    levels =["Easy","Medium","Hard"]

    for i,level in enumerate(levels):
        rect = pygame.Rect(170,230 + i * 90,300,65)
        pygame.draw.rect(screen,(80,80,80),rect)

        text = mode_font.render(level,True,(255,255,255))
        screen.blit(text,(260,245 + i * 90))

def draw_time():
    screen.fill((40,40,40))

    title = mode_font.render("Choose Time Control",True,(255,255,255))
    screen.blit(title,(155,140))

    levels = ["Bullet - 1 min","Blitz - 3 min","Rapid - 10 min"]

    for i,level in enumerate(levels):
        rect = pygame.Rect(170,230 + i * 90,300,65)
        pygame.draw.rect(screen,(80,80,80),rect)

        text = mode_font.render(level,True,(255,255,255))
        screen.blit(text,(195,245 + i * 90))

def draw_eval():
    score = bot.evaluate(board.board)
    value = score /100

    if score > 500:
        score = 500
    elif score < -500:
        score = -500 

    height = 340
    white_height = int((score + 500)/ 1000 * height)
    black_height = height - white_height

    pygame.draw.rect(screen,(230,230,230),(655,150,24,black_height))
    pygame.draw.rect(screen,(35,35,35),(655,150 + black_height,24,white_height))
    pygame.draw.rect(screen,(100,100,100),(655,150,24,height),2)

    font = pygame.font.SysFont(None,25)
    value = score / 100

    if value > 0:
        value ="+" + str(round(value,1))
    else:
        value = str(round(value,1))

    text = font.render(value,True,(255,255,255))
    screen.blit(text,(650,505))
 
def draw_clocks():
    font = pygame.font.SysFont(None,30)
    label_font = pygame.font.SysFont(None,20)

    white_min =int(white_time) // 60
    white_sec = int(white_time) % 60
    black_min = int(black_time) // 60
    black_sec = int(black_time) % 60

    pygame.draw.rect(screen,(100,100,100),(690,20,120,65))
    pygame.draw.rect(screen,(45,48,56),(690,555,120,65))

    if turn == "black":
        pygame.draw.rect(screen,(100,100,100),(690,20,120,65),3)
    else:
        pygame.draw.rect(screen,(100,100,100),(690,555,120,65),3)

    black_label = label_font.render("BLACK",True,(180,180,180))
    white_label = label_font.render("WHITE",True,(180,180,180))

    black = font.render(str(black_min)+":"+str(black_sec).zfill(2),True,(255,255,255))
    white = font.render(str(white_min)+":"+str(white_sec).zfill(2),True,(255,255,255))

    screen.blit(black_label,(700,25))
    screen.blit(black,(700,48))
    screen.blit(white_label,(700,560))
    screen.blit(white,(700,583))

def draw_history():
    title_font = pygame.font.SysFont(None,28)
    font = pygame.font.SysFont(None,19)

    title = title_font.render("Move History",True,(255,255,255))
    screen.blit(title,(685,115))

    start = max(0,len(history) - 20)

    if start % 2 != 0:
        start -= 1


    for i in range(start,len(history),2):
        row = (i - start) //2
        y = 155 + row * 30

        number = font.render(str(i//2 + 1)+ ".",True,(160,160,160))
        screen.blit(number,(685,y))

        white = font.render(history[i],True,(255,255,255))
        screen.blit(white,(705,y))


        if i+1 < len(history):
            black = font.render(history[i+1],True,(190,190,190))
            screen.blit(black,(765,y))

    for i in range(start,len(history),2):
        row = (i - start) //2
        y = 155 + row * 30

        number = font.render(str(i//2 + 1)+ ".",True,(160,160,160))

    small_font = pygame.font.SysFont(None,20)
    white_text = small_font.render("White captured:",True,(255,255,255))
    black_text = small_font.render("Black captured:",True,(255,255,255))

    screen.blit(white_text,(685,470))
    screen.blit(black_text,(685,515))

    x = 685
    for piece in white_captured:
        small_piece = pygame.transform.scale(images[piece],(18,18))
        screen.blit(small_piece,(x,485))
        x += 20

    x = 685
    for piece in black_captured:
        small_piece = pygame.transform.scale(images[piece],(18,18))
        screen.blit(small_piece,(x,530))
        x += 20
def draw_replay():
    font =pygame.font.SysFont(None,28)
    small_font = pygame.font.SysFont(None,24)

    back = pygame.Rect(655,540,75,40)
    next =pygame.Rect(740,540,75,40)

    pygame.draw.rect(screen,(70,70,70),back)
    pygame.draw.rect(screen,(200,180,120),back,2)
    pygame.draw.rect(screen,(70,70,70),next)
    pygame.draw.rect(screen,(200,180,120),next,2)

    text =font.render("BACK",True,(255,255,255))
    screen.blit(text,(665,550))
    text =font.render("NEXT",True,(255,255,255))
    screen.blit(text,(750,550))

    exit_rect = pygame.Rect(700,590,100,35)
    pygame.draw.rect(screen,(70,70,70),exit_rect)
    pygame.draw.rect(screen,(200,180,120),exit_rect,2)

    text = font.render("EXIT",True,(255,255,255))
    screen.blit(text,(725,598))

    if replay_index > 0 and replay_index -1 < len(ratings):
        rating = ratings[replay_index - 1]
    else:
        rating = "Starting position"

    label= small_font.render("Move rating:",True,(180,180,180))
    result=font.render(rating,True,(255,220,140))

    screen.blit(label,(680,430))
    screen.blit(result,(680,460))

def move_text(move):
    old_row = move[0]
    old_col = move[1]
    new_row = move[2]
    new_col =move[3]

    start = chr(old_col + 97) + str(8 - old_row)
    end = chr(new_col + 97) + str(8 - new_row)

    return start + "-" + end

def bot_move():
    global half_moves
    global turn,last_pawn,rights
    global white_king,black_king
    global white_left_rook,white_right_rook
    global black_left_rook,black_right_rook
    global game_over,message

    move = bot.get_move(board.board,"black",rights,last_pawn,difficulty)

    if move == None:
        if pieces.in_check(board.board,"black"):
            message = "Black is Checkmated"
        else:
            message = "Stalemate"
        game_over =True
        return

    history.append(move_text(move))
    
    old_board = [row.copy() for row in board.board]
    old_rights = rights.copy()
    old_last_pawn = last_pawn

    piece = board.board[move[0]][move[1]]
    captured = board.board[move[2]][move[3]]

    if captured != ".":
        black_captured.append(captured)
    elif piece.lower() =="p" and move[1] != move[3]:
        black_captured.append("P")

    if piece.lower() == "p" or captured !=".":
        half_moves = 0
    else:
        half_moves += 1
    board.board =bot.make_move(board.board,move)
    game_states.append([row[:] for row in board.board])
    ratings.append(bot.rate_move(old_board,board.board,"black",old_rights,old_last_pawn,move))

    rights = bot.update_rights(old_board,move,old_rights)
    white_king = rights[0]
    black_king = rights[1]
    white_left_rook = rights[2]
    white_right_rook = rights[3]
    black_left_rook = rights[4]
    black_right_rook=rights[5]

    last_pawn = bot.get_last(old_board,move)
    turn = "white"
    positions.append(get_position())

    if not pieces.has_move(board.board,turn,last_pawn,rights):
        if pieces.in_check(board.board,turn):
            message = "White is Checkmated"
        else:
            message = "Stalemate"
        game_over = True

        if pieces.insufficient(board.board):
            game_over = True
            message = "Draw by insufficient material"

        if half_moves >= 100:
            game_over = True
            message ="Draw by 50 move rule"

        if positions.count(get_position()) >= 3:
            game_over = True
            message = "Draw by Threefold Repetition"

while running:

    now = time.time()
    elapsed = now - last_time
    last_time = now
    if time_control != None and not game_over:
        if turn == "white":
            white_time -= elapsed
        else:
            black_time -= elapsed

        if white_time <= 0:
            white_time = 0
            game_over = True
            message = "Black wins on time"

        elif black_time <= 0:
            black_time = 0
            game_over = True
            message = "White wins on time"

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type== pygame.MOUSEBUTTONDOWN:

            if game_over and not analysis_mode:
                home_rect = pygame.Rect(250,365,140,40)

                if home_rect.collidepoint(event.pos):
                    game_over = False
                    game_mode= None
                    difficulty = None
                    time_control=None
                    board.reset_board()
                    game_states =[[row[:] for row in board.board]]
                    analysis_mode = False
                    replay_index = 0
                    ratings = []
                    turn ="white"
                    history =[]
                    white_captured =[]
                    black_captured =[]
                    positions =[]
                    selected = None
                    moves =[]

                analysis_rect = pygame.Rect(250,420,140,40)

                if analysis_rect.collidepoint(event.pos):
                    analysis_mode = True
                    replay_index = 0

                    if len(game_states) > 0:
                        board.board=[row[:] for row in game_states[0]]
                continue

            if game_over and analysis_mode:
                back_rect =pygame.Rect(655,540,75,40)
                next_rect=pygame.Rect(740,540,75,40)
                exit_rect = pygame.Rect(700,590,100,35)

                if exit_rect.collidepoint(event.pos):
                    analysis_mode=False
                    replay_index = len(game_states)-1
                    board.board =[row[:] for row in game_states[replay_index]]
                    continue

                if back_rect.collidepoint(event.pos):
                    replay_index =max(0,replay_index -1)
                elif next_rect.collidepoint(event.pos):
                    replay_index =min(len(game_states)- 1,replay_index +1)

                if len(game_states) > 0:
                    board.board = [row[:] for row in game_states[replay_index]]
                continue

            if promote:
                for i,choice in enumerate(choices):
                    rect = pygame.Rect(160 + i * 80,280,80,80)

                    if rect.collidepoint(event.pos):
                        r,c = pos

                        if board.board[r][c] == "P":
                            board.board[r][c] = choice
                        else:
                            board.board[r][c] = choice.lower()

                       
                        game_states.append([row[:]for row in board.board])
                        ratings.append("Good")

                        promote = False
                        pos = None

                        if turn == "white":
                            turn = "black"
                        else:
                            turn ="white"

                        positions.append(get_position())

                        if positions.count(get_position()) >=3:
                            game_over = True
                            message = "Draw by Threefold repetition"

                        if pieces.in_check(board.board,turn):
                            if not pieces.has_move(board.board,turn,last_pawn,rights):
                                game_over = True
                                message = turn.capitalize() + "is checkmated"
                        else:
                            if not pieces.has_move(board.board,turn,last_pawn,rights):
                                game_over = True
                                message = "Stalemate"

                        selected = None
                        moves = []

                        if game_mode =="bot" and turn =="black" and not game_over and not promote:
                            bot_move()

                        break
                continue

            if game_mode == None:

                if pygame.Rect(150, 250, 340, 65).collidepoint(event.pos):
                    game_mode = "pvp"
                elif pygame.Rect(150, 350, 340, 65).collidepoint(event.pos):
                    game_mode = "bot"
                continue

            elif game_mode == "bot" and difficulty == None:
                levels = ["easy", "medium", "hard"]

                for i,level in enumerate(levels):
                    rect = pygame.Rect(170,230 + i * 90,300,65)

                    if rect.collidepoint(event.pos):
                        difficulty = level
                continue

            elif time_control == None:
                levels =["bullet","blitz","rapid"]
                times = [60,180,600]

                for i,level in enumerate(levels):
                    rect = pygame.Rect(170,230 + i * 90 ,300,65)

                    if rect.collidepoint(event.pos):
                        time_control = level
                        clock_time = times[i]
                        white_time = clock_time
                        black_time = clock_time
                        last_time = time.time()
                continue

               

            if game_mode == "bot" and turn == "black":
                continue
            
            x = event.pos[0] // 80
            y= event.pos[1] // 80

            if selected == None:
                piece = board.board[y][x]
                if piece =="P" and turn =="white" or piece =="p" and turn =="black":
                    selected=(y,x)
                    rights = [white_king,black_king,white_left_rook,white_right_rook,black_left_rook,black_right_rook]
                    moves = pieces.legal(board.board,y,x,turn,rights,last_pawn)
                elif piece == "R" and turn=="white" or piece =="r" and turn =="black":
                    selected =(y,x)
                    rights = [white_king,black_king,white_left_rook,white_right_rook,black_left_rook,black_right_rook]
                    moves = pieces.legal(board.board,y,x,turn,rights,last_pawn)
                elif piece == "B" and turn =="white" or piece == "b" and turn =="black":
                    selected =(y,x)
                    rights = [white_king,black_king,white_left_rook,white_right_rook,black_left_rook,black_right_rook]
                    moves = pieces.legal(board.board,y,x,turn,rights,last_pawn)
                elif piece == "N" and turn=="white" or piece == "n" and turn=="black":
                     selected =(y,x)
                     rights = [white_king,black_king,white_left_rook,white_right_rook,black_left_rook,black_right_rook]
                     moves = pieces.legal(board.board,y,x,turn,rights,last_pawn)
                elif piece == "Q" and turn=="white" or piece == "q" and turn =="black":
                    selected = (y,x)
                    rights = [white_king,black_king,white_left_rook,white_right_rook,black_left_rook,black_right_rook]
                    moves = pieces.legal(board.board,y,x,turn,rights,last_pawn)
                elif piece == "K" and turn=="white" or piece == "k" and turn=="black":
                    selected = (y,x)
                    rights = [white_king,black_king,white_left_rook,white_right_rook,black_left_rook,black_right_rook]
                    moves = pieces.legal(board.board,y,x,turn,rights,last_pawn)
            else:

                if(y,x) in moves:
                    old_y,old_x = selected
                    history.append(move_text((old_y,old_x,y,x)))
                    old_last_pawn = last_pawn
                    old_board = [row.copy() for row in board.board]
                    old_rights = rights.copy()
                    old_color = turn
                    old_last_pawn = last_pawn
                    piece = board.board[old_y][old_x]

                    captured = board.board[y][x]

                    if captured !=".":
                        if turn == "white":
                            white_captured.append(captured)
                        else:
                            black_captured.append(captured)

                    elif piece.lower() =="p" and old_x != x:
                        if turn == "white":
                            white_captured.append("p")
                        else:
                            black_captured.append("P")

                    

                    if piece.lower() == "p" or board.board[y][x] != ".":
                        half_moves = 0
                    else:
                        half_moves +=1
                    
                    if old_last_pawn != None:
                        if piece.lower() == "p" and old_x != x and board.board[y][x]==".":
                                board.board[old_last_pawn[0]][old_last_pawn[1]] ="."

                    last_pawn = None

                    if piece == "P" and old_y -y ==2:
                        last_pawn = (y,x)
                    elif piece =="p" and y - old_y == 2:
                        last_pawn =(y,x)


                    if board.board[y][x] == "R" and y == 7 and x == 0:
                        white_left_rook = True
                    elif board.board[y][x] =="R" and y==7 and x == 7:
                        white_right_rook = True

                    if board.board[y][x] =="r" and y == 0 and x==0:
                        black_left_rook = True
                    elif board.board[y][x] == "r" and y == 0 and x ==7:
                        black_right_rook = True

                    if piece == "K":
                        white_king = True
                    elif piece == "k":
                        black_king = True

                    if piece == "R" and old_y == 7 and old_x == 0:
                       white_left_rook = True
                    elif piece =="R" and old_y ==7 and old_x ==7:
                        white_right_rook = True

                    if piece == "r" and old_y ==0 and old_x == 0:
                        black_left_rook = True
                    elif piece == "r" and old_y == 0 and old_x == 7:
                        black_right_rook =True

                    board.board[y][x] = piece
                    board.board[old_y][old_x] ="."

                    if piece=="K" and old_y ==7 and old_x == 4 and y ==7 and x ==6:
                        board.board[7][5] ="R"
                        board.board[7][7] ="."

                    elif piece == "K" and old_y == 7 and old_x == 4 and y ==7 and x==2:
                        board.board[7][3] ="R"
                        board.board[7][0]="."

                    elif piece == "k" and old_y==0 and old_x==4 and y == 0 and x ==6:
                        board.board[0][5] ="r"
                        board.board[0][7] ="."

                    elif piece =="k" and old_y ==0 and old_x == 4 and y == 0 and x==2:
                        board.board[0][3] ="r"
                        board.board[0][0] ="."

                    if board.board[y][x]=="P" and y == 0 or board.board[y][x] == "p" and y == 7:
                        promote = True
                        pos = (y,x)
                    
                    else:
                        game_states.append([row[:]for row in board.board])
                        ratings.append(bot.rate_move(old_board,board.board,old_color,old_rights,old_last_pawn,(old_y,old_x,y,x)))
                        if turn =="white":
                            turn="black"
                        else:
                            turn ="white"

                        positions.append(get_position())

                        if positions.count(get_position()) >= 3:
                            game_over =True
                            message ="Draw by Threefold Repetition"

                    if half_moves >= 100:
                        game_over = True
                        message = "Draw by 50 move rule"

                    if pieces.in_check(board.board,turn):
                        if not pieces.has_move(board.board,turn,last_pawn,rights):
                            game_over = True
                            message = turn.capitalize()+"is Checkmated"
                    else:
                        if not pieces.has_move(board.board,turn,last_pawn,rights):
                            game_over = True
                            message ="Stalemate"
                    if pieces.insufficient(board.board):
                        game_over =True
                        message="Draw by insufficient material"
                    
                    selected =None
                    moves =[]

                    if game_mode == "bot" and turn =="black" and not game_over and not promote:
                        bot_move()
                else:
                   piece = board.board[y][x]
                   if piece != "." and (piece.isupper() and turn == "white" or piece.islower() and turn == "black"):
                       selected = (y,x)
                       moves = pieces.legal(board.board,y,x,turn,rights,last_pawn)
                   else:
                       selected = None 
                       moves = []

                       if game_mode =="bot" and turn =="black" and not game_over and not promote:
                           bot_move()

            
        if game_mode == None:
            draw_menu()

        elif game_mode == "bot" and difficulty == None:
            draw_difficulty()

        elif time_control ==None:
            draw_time()

        else:
            screen.fill((28,30,36),(640,0,180,640))
            white_check = pieces.in_check(board.board,"white")
            black_check = pieces.in_check(board.board,"black")

            for row in range(8):
                for col in range(8):
                    x = col * 80
                    y= row * 80

                    if (row + col) % 2 == 0:
                        screen.blit(light,(x,y))
                    else:
                        screen.blit(dark,(x,y))

                    piece = board.board[row][col]

                    if (row,col) in moves:
                        if piece ==".":
                            pygame.draw.circle(screen,(128,128,128),(x+40,y+40),10)
                        else:
                            pygame.draw.circle(screen,(100,100,100),(x+40,y+40),35,4)

                    if piece != ".":
                        screen.blit(images[piece],(x+5,y+5))

                    if piece == "K" and white_check:
                        pygame.draw.rect(screen,(255,0,0),(x,y,80,80),5)
                    if piece == "k" and black_check:
                        pygame.draw.rect(screen,(255,0,0),(x,y,80,80),5)

                    if selected ==(row,col):
                        pygame.draw.rect(screen,selected_color,(x,y,80,80),4)

            draw_eval()

            if not analysis_mode:
               draw_clocks()
            draw_history()

            if game_over and analysis_mode:
              draw_replay()

        

    if game_over and not analysis_mode:
        
        pygame.draw.rect(screen,(25,25,30),(90,220,460,270))
        pygame.draw.rect(screen,(180,150,90),(90,220,460,270),3)

        if "checkmate" in message.lower():
            title ="CHECKMATE"
        elif "stalemate" in message.lower():
            title ="STALEMATE"
        else:
            title ="DRAW"

        title_font = pygame.font.SysFont(None,48)
        msg_font = pygame.font.SysFont(None,28)

        text = title_font.render(title,True,(255,200,100))
        detail = msg_font.render(message,True,(255,255,255))
        screen.blit(text,(210,275))
        screen.blit(detail,(110,345))

        home_rect = pygame.Rect(250,390,140,40)
        pygame.draw.rect(screen,(70,70,70),home_rect)
        pygame.draw.rect(screen,(200,180,120),home_rect,2)

        home_font = pygame.font.SysFont(None,28)
        home_text = home_font.render("HOME",True,(255,255,255))
        screen.blit(home_text,(290,400))

        analysis_rect=pygame.Rect(225,440,190,40)
        pygame.draw.rect(screen,(70,70,70),analysis_rect)
        pygame.draw.rect(screen,(200,180,120),analysis_rect,2)

        analysis_font = pygame.font.SysFont(None,25)
        analysis_text = analysis_font.render("GAME ANALYSIS",True,(255,255,255))
        screen.blit(analysis_text,(260,448))
        
    if promote:
        for i,choice in enumerate(choices):
            x =160 + i * 80
            pygame.draw.rect(screen,(210,190,150),(x,280,80,80))
            pygame.draw.rect(screen,(80,60,40),(x,280,80,80),2)

            piece = choice

            if board.board[pos[0]][pos[1]] == "p":
                piece = choice.lower()
            screen.blit(images[piece],(x + 5,285))
    pygame.display.update() 

pygame.quit()  
