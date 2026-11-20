import pygame

TS = 64
WS = 15

def create_background():
    background = pygame.Surface((TS*WS, WS*TS))

    cavern = pygame.image.load("Background.png")

    tile_floor = pygame.image.load("tile2.png")
    
    background.blit(cavern)
    
    tile_rects = []
    for x in range(WS):
        background.blit(tile_floor, (TS*x, 540-TS))
        tile_rects.append(pygame.Rect(TS*x, 540-TS, TS, TS))
    
    
    return background, tile_rects


