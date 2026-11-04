import pygame

TS = 16
WS = 63
def create_background():
    background = pygame.Surface((TS*WS, WS*TS))
    tilemap = pygame.image.load("ForgottenDungeon.png")

    tile = (6*TS, 6*TS, TS, TS)

    
    for y in range (WS):
        for x in range (WS):
            background.blit(tilemap, (TS*x, y*TS), tile)
   

    return background