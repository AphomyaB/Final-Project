import pygame
from tile import Tile

TS = 64
WS = 15

def create_background():
    background = pygame.Surface((TS*WS, WS*TS))

    cavern = pygame.image.load("Background.png")

    tile_floor_img = pygame.image.load("tile2.png").convert_alpha()
    tile_img = pygame.image.load("tile27.png").convert_alpha()
    
    tile_group = pygame.sprite.Group()
    
    background.blit(cavern)
    
    tile_rects = []
    for x in range(WS):
        t = Tile(TS*x, 540-TS, TS, TS, tile_floor_img)
        background.blit(t.image, t.rect.topleft)
        tile_group.add(t)
    
    
    floating_tiles = [
        (3,6), (4,6), (5,6),
        (0,4), (10,4),
        (6,3), (7,3)        
    ]
    
    for col, row in floating_tiles:
        t = Tile(col * TS, row*TS, TS, TS, tile_img)
        background.blit(t.image, t.rect.topleft)
        tile_group.add(t)
    
    return background, tile_group


