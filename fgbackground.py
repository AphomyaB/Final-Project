import pygame


def create_background():
    background = pygame.Surface((1000, 700))
    water = pygame.image.load("background_terrain.png")
    sand = pygame.image.load("terrain_dirt_top_a.png")
    sw = pygame.image.load("seaweed_green_a_outline.png")

    for y in range (WS):
        for x in range (WS):
            background.blit(water, (TS*x, y*TS))

    for _ in range(3):
        x = random.randint(0, (WS-1)*TS)
        y = random.randint((WS-2)*TS, (WS-2)*TS)
        background.blit(sw, (x, y)) 

     
    for x in range(WS):
        background.blit(sand, (TS*x, WS*TS-TS))      

    return background