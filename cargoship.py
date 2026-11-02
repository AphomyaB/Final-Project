import pygame

import pygame

player_SPEED = 2

class Ship(pygame.sprite.Sprite):
    
    def __init__(self, x,y):
        super().__init__()
        
        tilemap = pygame.image.load("Raumschiff.png")
        self.image = tilemap.subsurface((0, 290, 230, 145))
        self.rect = self.image.get_rect()
        self.rect.center = (x,y)
        self.vx = 0
        self.vy = 0

    def handle_event (self, event):
         if event.type==pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.vy -= player_SPEED
            elif event.key == pygame.K_DOWN:
                self.vy += player_SPEED
            elif event.key == pygame.K_LEFT:
                self.vx -= player_SPEED
            elif event.key ==  pygame.K_RIGHT:
                self.vx += player_SPEED
                
    def update(self):
        self.rect.x += self.vx
        self.rect.y += self.vy
        if self.rect.x<0:
            self.rect.x = 0
        if self.rect.y<0:
            self.rect.y = 0
        if self.rect.right>1000:
            self.rect.right = 1000
        if self.rect.bottom>700:
            self.rect.bottom = 700
            
    def draw(self, screen):
        screen.blit(self.image, (self.rect))





