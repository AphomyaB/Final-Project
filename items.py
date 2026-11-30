import pygame


class Capsule(pygame.sprite.Sprite):
    def __init__(self, centerx, bottom):
        super().__init__()
        self.image = pygame.image.load("hole2.png").convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.centerx = centerx
        self.rect.bottom = bottom
        
class Drone(pygame.sprite.Sprite):
    def __init__(self, x, y, left, right):
        super().__init__()
        sheet = pygame.image.load("Idle.png").convert_alpha()
        self.frames = []
        for i in range(4):
            frame = sheet.subsurface(pygame.Rect(i*48, 0, 48, 48))
            self.frames.append(pygame.transform.scale(frame,(64,64)))
        self.current_frame = 0
        self.image = self.frames[0]
        self.rect = self.image.get_rect()
        self.rect.x=x
        self.rect.y = y
        self.speed = 2
        self.left = left
        self.right = right
        
    def update(self):
        self.rect.x += self.speed
        if self.rect.x<self.left or self.rect.right > self.right:
            self.speed = -self.speed
            
        self.current_frame += 0.15
        if self.current_frame >= len(self.frames):
            self.current_frame = 0
        self.image = self.frames[int(self.current_frame)]
        if self.speed <0:
            self.image = pygame.transform.flip(self.image, True, False)
            
class Chest(pygame.sprite.Sprite):
    def __init__ (self, centerx, bottom):
        super().__init__()
        self.image = pygame.image.load("chest.png").convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.centerx = centerx
        self.rect.bottom = bottom + 32
        self.done = False
    
    def deliver(self):
        self.done = True
        self.image.set_alpha(110)
        
class OxygenTank(pygame.sprite.Sprite):
    def __init__(self, centerx, bottom):
        super().__init__()
        image = pygame.image.load("oxygen.png").convert_alpha()
        self.image = pygame.transform.scale(image, (50,50))
        self.rect = self.image.get_rect()
        self.rect.centerx = centerx
        self.rect.bottom = bottom + 12