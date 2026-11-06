import pygame
from cargoship import Ship
from fgbackground import create_background
from character import *

screen = pygame.display.set_mode((960,540))

running = True

cargo = Ship(30,30)
pygame.init()
clock = pygame.time.Clock()
mc = Astronaut(0,400)
background = create_background()
all_sprites = pygame.sprite.Group(mc)
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        cargo.handle_event(event)
    
        
    cargo.update()
    
    
    screen.blit(background, (0,0))
    
    all_sprites.update()
    all_sprites.draw(screen)
    
    pygame.display.flip()
    clock.tick(60)
     
        
pygame.quit()