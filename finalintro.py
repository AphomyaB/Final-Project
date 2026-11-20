import pygame
from cargoship import Ship
from fgbackground import create_background
from character import *

screen = pygame.display.set_mode((960,540))

running = True

pygame.init()
clock = pygame.time.Clock()
mc = Astronaut(0,476)
background, tile_rects = create_background()

all_sprites = pygame.sprite.Group(mc)
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    
    screen.blit(background, (0,0))

    
    all_sprites.update()
    all_sprites.draw(screen)
    
    pygame.display.flip()
    clock.tick(60)
     
        
pygame.quit()