import pygame
from fgbackground import create_background
from items import Capsule, Drone, Chest, OxygenTank

TS = 64
FLOOR = 476
NUM_LEVELS = 2


def load_level(level, mc):
    capsules = pugame.sprite.Group()
    chests = pygame.sprite.Group()
    o2tanks = pygame.sprite.Group()
    drones = pygame.sprite.Group()

if level == 1: ##will add details later, getting basic format down now
    tiles = []
    capsules.add(Capsule())
    capsules.add(Capsule())
    capsules.add(Capsule())
    chests.add(Chest())
    chests.add(Chest())
    chests.add(Chest())
    o2_tanks.add(OxygenTank())
    o2_tanks.add(OxygenTank())            
    drones.add(Drone())