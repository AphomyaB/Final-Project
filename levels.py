import pygame
from fgbackground import create_background
from items import Capsule, Drone, Chest, OxygenTank

TS = 64
FLOOR = 476
NUM_LEVELS = 3


def load_level(level, mc):
    capsules = pygame.sprite.Group()
    chests = pygame.sprite.Group()
    o2_tanks = pygame.sprite.Group()
    drones = pygame.sprite.Group()
    if level == 1: 
        tiles = [(3,5), (4,5),(5,5),(0,4),(10,4), (6,3), (7,3)]
        capsules.add(Capsule(4*TS+32, 5*TS))
        capsules.add(Capsule(0*TS+32, 4*TS))
        capsules.add(Capsule(8*TS+32, FLOOR))
        chests.add(Chest(10*TS+32, 4*TS))
        chests.add(Chest(7*TS+32, 3*TS))
        chests.add(Chest(12*TS+32, FLOOR))
        o2_tanks.add(OxygenTank(5*TS+32,5*TS))
        o2_tanks.add(OxygenTank(2*TS+32, FLOOR))            
        drones.add(Drone(250, 410, 250, 650))

    elif level == 2: 
        tiles = [(1,5), (2,5),(4,4),(5,4),(7,5), (8,5), (10,3), (11,3), (13, 4), (14,4)]
        capsules.add(Capsule(2*TS+32, 5*TS))
        capsules.add(Capsule(5*TS+32, 4*TS))
        capsules.add(Capsule(8*TS+32, 5*TS))
        chests.add(Chest(11*TS+32, 3*TS))
        chests.add(Chest(14*TS+32, 4*TS))
        chests.add(Chest(12*TS+32, FLOOR))
        o2_tanks.add(OxygenTank(1*TS+32,5*TS))
        o2_tanks.add(OxygenTank(7*TS+32, 5*TS))
        o2_tanks.add(OxygenTank(10*TS+32, 3*TS))            
        drones.add(Drone(130, 410, 130, 600))
        drones.add(Drone(600, 268, 600, 900))


    else: 
        tiles = [(0,5), (1,5),(3,4),(4,4),(6,3), (7,3), (9,4), (10,4), (12, 3), (13,3)]
        capsules.add(Capsule(1*TS+32, 5*TS))
        capsules.add(Capsule(4*TS+32, 4*TS))
        capsules.add(Capsule(10*TS+32, 4*TS))
        chests.add(Chest(7*TS+32, 3*TS))
        chests.add(Chest(13*TS+32, 3*TS))
        chests.add(Chest(6*TS+32, FLOOR))
        o2_tanks.add(OxygenTank(3*TS+32, 4*TS))
        o2_tanks.add(OxygenTank(9*TS+32, 4*TS))
        o2_tanks.add(OxygenTank(2*TS+32, FLOOR))            
        drones.add(Drone(300, 410, 100, 500))
        drones.add(Drone(700, 410, 550, 900))
        drones.add(Drone(500, 330, 330, 700))

    background, tile_group = create_background(tiles)
    mc.rect.topleft = (40, 100)
    mc.vel_y = 0
    return background, tile_group, capsules, chests, o2_tanks, drones

