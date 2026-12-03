import pygame
from fgbackground import create_background
from character import *
from items import Capsule, Drone
from highscore import load_scores, add_scores
from levels import load_level, NUM_LEVELS

screen = pygame.display.set_mode((960,540))

running = True

pygame.init()
clock = pygame.time.Clock()
pygame.mixer.music.load("Space Main Theme.mp3")
pygame.mixer.music.set_volume(0.4)
pygame.mixer.music.play(-1)

mybigfont = pygame.font.Font("Pixel Game.otf", 117)
text1 = mybigfont.render("Lunar Delivery", True, (228, 214, 162))
mysmallfont = pygame.font.Font("Pixel Game Extrude.otf", 114)
mybrownactuallysmallfont = pygame.font.Font("Pixel Game Extrude.otf", 30)

myactuallysmallfont = pygame.font.Font("Pixel Game.otf", 70)

text2 = mysmallfont.render("Lunar Delivery", True, (76, 73, 63))
text1_rect = text1.get_rect()
text1_rect.center = (480,190)
text2_rect = text2.get_rect()
text2_rect.center = (480,180)
text3 = mybigfont.render("Game Over :( ", True, (255,255,255))
text4 = myactuallysmallfont.render("Press Spacebar to exit!", True, (255,255,255))
text5 = mybigfont.render("You win! ", True, (255,255,255))
text3_rect = text3.get_rect()
text3_rect.center = (480, 130)
text4_rect = text4.get_rect()
text4_rect.center = (480, 480)
text5_rect = text5.get_rect()
text5_rect.center = (480, 130)

display_font = pygame.font.Font("Pixel Game.otf", 30)


def draw_scores(scores, y):
    title = display_font.render("Top 5", True, (228, 214, 162))
    screen.blit(title, title.get_rect(center = (480, y)))
    for i in range(len(scores)):
        line = display_font.render(str(i+1) + ".  " + str(scores[i]), True, (255,255,255))
        screen.blit(line, line.get_rect(center = (480, y + 30 + i * 28)))


mc = Astronaut(0,476)
level = 1
score = 0
scores = load_scores()
oxygen = 100
hit_timer = 0
carrying = False
delivered = 0
game_over = False
won = False

background, tile_group, capsules, chests, o2_tanks, drones = load_level(level, mc)

#intro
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
    draw_scores (scores, 300)
    start = display_font.render("Press Space for instructions", True, (255,255,255))
    startbrown = mybrownactuallysmallfont.render("Press Space for instructions", True, (76, 73, 63))
    screen.blit(startbrown, start.get_rect(center = (480, 480)))    
    screen.blit(start, start.get_rect(center = (480, 480)))
    pygame.display.flip()

shade = pygame.Surface((960,540))
shade.set_alpha(170)
shade.fill((0,0,0))

instructions = [
    "How to play",
    "Left/Right Arrows: Move",
    "Space or Up Arrow: Jump",
    "Grab the floating rock capsules and carry it to the chests",
    "You can only carry one at a time",
    "Fill every chest to clear the level",
    "Oxygen tanks refill your oxygen",
    "Drones drain oxygen, so avoid them",
    "If your oxygen hits 0, its GAME OVER"
]
#instructions
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
        
    screen.blit(background, (0,0))
    screen.blit(shade, (0,0))
    
    for i in range(len(instructions)):
        if i == 0:
            color = (228,214,162)
        else:
            color = (255,255,255)
        
        line = display_font.render(instructions[i], True, color)
        screen.blit(line, line.get_rect(center = (480, 70 + i * 40)))
        
    start = display_font.render("Press Space to start!", True, (228, 214, 162))
    screen.blit(start, start.get_rect(center = (480,490)))
    
    pygame.display.flip()



#game
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if game_over or won:    
                running = False
    
    screen.blit(background, (0,0))

    if game_over or won:
        if game_over:
            screen.blit(text3, text3_rect)
        else:
            screen.blit(text5, text5_rect)
        final = display_font.render ("Your score" + str(score), True, (255,255,255))
        draw_scores(scores, 265)
        screen.blit(text4, text4_rect)
    else:
        mc.update(tile_group)
        drones.update()
        
        oxygen -= 0.05
        
        if not carrying:
            if pygame.sprite.spritecollide(mc, capsules, True):
                carrying = True
                
        if carrying:
            for chest in chests:
                if not chest.done and mc.rect.colliderect(chest.rect):
                    chest.deliver()
                    carrying = False
                    delivered += 1
                    score += 100
                    break
        if pygame.sprite.spritecollide(mc, o2_tanks, True):
            oxygen = min(100, oxygen +30)
            
        if hit_timer > 0:
            hit_timer -= 1
        elif pygame.sprite.spritecollide(mc, drones, False):
            oxygen -= 20
            hit_timer = 60
            mc.vel_y = -6
            
        if oxygen <=0:
            game_over = True
            scores = add_scores(score, scores)
        elif delivered == len(chests):
            score += 200 + int(oxygen)
            level += 1
            if level > NUM_LEVELS:
                won = True
                scores = add_scores(score, scores)
            else:
                background, tile_group, capsules, chests, o2_tanks, drones, = load_level(level, mc)
                carrying = False
                delivered = 0
                oxygen = min(100, oxygen +30)
        
        chests.draw(screen)
        capsules.draw(screen)
        o2_tanks.draw(screen)
        drones.draw(screen)
        if hit_timer > 0 and (hit_timer//5) % 2 == 0:
            hurt_image = mc.image.copy()
            hurt_image.fill((255, 80, 80), special_flags = pygame.BLEND_RGB_MULT)
            screen.blit(hurt_image, mc.rect)
        else:
            screen.blit(mc.image, mc.rect)
        
        #info bar
        pygame.draw.rect(screen, (0,0,0),(10,10, 204, 20))
        pygame.draw.rect(screen, (90, 200, 255), (12,12, int(2*max(oxygen, 0)), 16))
        if len(scores)>0:
            best = scores[0]
        else:
            best = 0
        score_text = display_font.render("Score " + str(score), True, (255, 255, 255))
        best_text = display_font.render("Best " + str(best), True, (255, 255, 255))
        level_text = display_font.render("Level " + str(level), True, (255, 255, 255))
        chest_text = display_font.render("Chests " + str(delivered) + "/" + str(len(chests)), True, (255, 255, 255))
        screen.blit(score_text, (10, 36))
        screen.blit(best_text, (10, 62))
        screen.blit(level_text, (740, 10))
        screen.blit(chest_text, (740, 36))
        if carrying:
            carry_text = display_font.render("Carrying capsule", True, (60,220,120))
            screen.blit(carry_text, (690, 62))



        
    
    pygame.display.flip()
    clock.tick(60)
     
        
pygame.quit()