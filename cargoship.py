import pygame

import pygame

player_SPEEDY = 2
player_SPEEDx = 0.25

GRAVITY = 0.05
class Ship(pygame.sprite.Sprite):
    
    def __init__(self, x,y):
        super().__init__()
        
        tilemap = pygame.image.load("Raumschiff.png")
        raw_image = tilemap.subsurface((0, 290, 230, 145))
        self.image = pygame.transform.smoothscale(raw_image, (150, 75))
        self.rect = self.image.get_rect()
        self.rect.center = (x,y)
        self.vx = 0
        self.vy = 0
        

    def handle_event (self, event):
        pass
                
    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.vy = -player_SPEEDY
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.vy = player_SPEEDY
        
            
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vx -= player_SPEEDx
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vx += player_SPEEDx
        else:
            self.vx = 0
            
        self.vy += GRAVITY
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





