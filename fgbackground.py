import pygame

TS = 16
WS = 63
def create_background():
    background = pygame.Surface((960, 540))
    tilemap = pygame.image.load("Background.png")

    tile = (6*TS, 6*TS, TS*2, TS*4)

    
    for y in range (WS):
        for x in range (WS):
            background.blit(tilemap, (0,0))
   

    return background