import pygame
from fgbackground import create_background
from character import *
from items import Capsule, Drone

screen = pygame.display.set_mode((960,540))

running = True

pygame.init()

mybigfont = pygame.font.Font("Pixel Game.otf", 117)
text1 = mybigfont.render("Lunar Delivery", True, (228, 214, 162))
mysmallfont = pygame.font.Font("Pixel Game Extrude.otf", 114)
text2 = mysmallfont.render("Lunar Delivery", True, (76, 73, 63))
text1_rect = text1.get_rect()
text1_rect.center = (480,190)
text2_rect = text2.get_rect()
text2_rect.center = (480,180)
text3 = mybigfont.render("Game Over :( ", True, (255,255,255))
text4 = mysmallfont.render("Press Spacebar to exit!", True, (255,255,255))
text3_rect = text3.get_rect()
text3_rect.center = (320,220)
text4_rect = text4.get_rect()
text4_rect.center = (320,420)



pygame.init()
clock = pygame.time.Clock()
mc = Astronaut(0,476)
background, tile_group = create_background()

all_sprites = pygame.sprite.Group(mc)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
    screen.blit(background, (0,0))
    screen.blit(text2, text2_rect)
    screen.blit(text1, text1_rect)
    pygame.display.flip()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    
    screen.blit(background, (0,0))

    mc.update(tile_group)
    all_sprites.draw(screen)
    
    pygame.display.flip()
    clock.tick(60)
     
        
pygame.quit()