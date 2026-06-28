import pygame
from entities.Entity import Entity

class Obstacle(Entity):
    def __init__(self, x, y, width=60, height=60, speed=8, image_path=None):
        super().__init__(x, y, width, height, image_path, color=(204, 0, 0))
        self.speed = speed

    def update(self):
        self.rect.x -= self.speed