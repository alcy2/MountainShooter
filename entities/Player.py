import pygame
from entities.Entity import Entity


class Player(Entity):
    def __init__(self, x, y, width=70, height=80, image_path=None):
        super().__init__(x, y, width, height, image_path, color=(0, 102, 204))

        self.base_y = y
        self.velocity_y = 0
        self.velocity_x = 5
        self.gravity = 0.8
        self.jump_force = -17
        self.is_jumping = False

        self.frame_index = 0
        self.animation_speed = 0.15

    def jump(self):
        if not self.is_jumping:
            self.velocity_y = self.jump_force
            self.is_jumping = True

    def move_left(self):
        self.rect.x -= self.velocity_x
        if self.rect.x < 0:
            self.rect.x = 0

    def move_right(self, max_width):
        self.rect.x += self.velocity_x
        if self.rect.x > max_width - self.width:
            self.rect.x = max_width - self.width

    def update(self):
        self.velocity_y += self.gravity
        self.rect.y += self.velocity_y

        if self.rect.y >= self.base_y:
            self.rect.y = self.base_y
            self.velocity_y = 0
            self.is_jumping = False