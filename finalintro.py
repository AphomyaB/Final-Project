import pygame
from cargoship import Ship

screen = pygame.display.set_mode((1000,700))

running = True

cargo = Ship(30,30)
pygame.init()
clock = pygame.time.Clock()



while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        cargo.handle_event(event)
    
        
    cargo.update()
    
    
    screen.fill((128, 128, 128))
    

     
    cargo.draw(screen)
    
    pygame.display.flip()
    clock.tick(60)
     
        
pygame.quit()