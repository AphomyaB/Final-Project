import pygame
pygame.init()


screen = pygame.display.set_mode((960,540))
spritesheet = pygame.image.load("astronautsheet.png").convert_alpha()

class Astronaut(pygame.sprite.Sprite):
    def __init__(self, x,y):
        super().__init__()
        self.state = 'IDLE'
        self.facing_right = True
        self.animations = {}
        self.current_frame = 0
        self.animation_speed = 0.15
        self.is_jumping = False
        self.gravity = 0.5
        self.vel_y = 0
        self.jump_strength = -12.5
        self.load_animations()
        self.image = self.animations[self.state][0]
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.ground_y = 430
        self.foot_pad = 15
        
        
        
        
    def load_frames(self, sheet, x, y, frame_width, frame_height, num_frames):
        frames = []

        for i in range(num_frames):
            frame = sheet.subsurface(
                pygame.Rect(x + i * frame_width, y, frame_width, frame_height)
            )
            frames.append(frame)

        return frames

    def load_animations(self):
        self.animations['IDLE'] = self.load_frames(spritesheet, 0, 0, 64, 64, 4)
        self.animations['RUN'] = self.load_frames(spritesheet, 0, 128, 64, 64, 4)
        self.animations['JUMP'] = self.load_frames(spritesheet, 0, 192, 64, 64, 4)
        
    def set_state(self, new_state):
        if self.state != new_state:
            self.state = new_state
            self.current_frame = 0

    def update(self, tile_group):
        frames = self.animations[self.state]
        self.current_frame += self.animation_speed
        if self.current_frame >= len(frames):
            self.current_frame = 0
        frame = frames[int(self.current_frame)]
        if not self.facing_right:
            frame = pygame.transform.flip(frame, True, False)
        self.image = frame
      
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE] and not self.is_jumping:
            self.set_state('JUMP')
            self.is_jumping = True
            self.vel_y = self.jump_strength
            self.rect.y -= 5
        elif keys[pygame.K_RIGHT]:
            self.set_state('RUN')
            self.rect.x += 3
            self.facing_right = True
        elif keys[pygame.K_LEFT]:
            self.set_state('RUN')
            self.rect.x -= 3
            self.facing_right = False
        else:
            self.set_state('IDLE')
        
        prev_feet = self.rect.bottom - self.foot_pad
        
        self.vel_y +=self.gravity
        self.rect.y += self.vel_y
        
        on_ground = False
        feet = self.rect.bottom - self.foot_pad
        if self.vel_y >= 0:
            for tile in tile_group:
                over_tile = self.rect.right> tile.rect.left + 8 and self.rect.left < tile.rect.right - 8
                if over_tile and prev_feet <= tile.rect.top <= feet:
                    self.rect.bottom = tile.rect.top + self.foot_pad
                    self.vel_y = 0
                    self.is_jumping = False
                    on_ground = True
                    break
        if not on_ground:
            self.is_jumping = True
        


            
            
        if self.rect.x<0:
            self.rect.x = 0
        if self.rect.y<0:
            self.rect.y = 0
        if self.rect.right>960:
            self.rect.right = 960
        if self.rect.bottom>540:
            self.rect.bottom = 540    