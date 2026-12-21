import pygame
import board

pygame.init()

screen = pygame.display.set_mode((640,640))
pygame.display.set_caption("64Core")

light = pygame.image.load("png/tile_light.png")
dark = pygame.image.load("png/tile_dark.png")

light =pygame.transform.scale(light,(80,80))
dark = pygame.transform.scale(dark,(80,80))

pieces={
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

for piece in pieces:
    pieces[piece]=pygame.image.load("png/"+ pieces[piece]+".png")
    pieces[piece]=pygame.transform.scale(pieces[piece],(70,70))
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    for row in range(8):
        for col in range(8):
            x = col*80
            y = row * 80

            if (row+col) % 2 == 0:
                screen.blit(light,(x,y))
            else:
                screen.blit(dark,(x,y))

            piece =board.board[row][col]

            if piece != ".":
                screen.blit(pieces[piece],(x + 5,y + 5))
    pygame.display.update() 

pygame.quit()     
