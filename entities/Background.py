import pygame
import sys
import os


def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


class Background:
    def __init__(self, width, height, speed=5, image_path=None):
        self.width = width
        self.height = height
        self.speed = speed
        self.x1 = 0
        self.x2 = self.width
        self.image_path = image_path
        self.load_background(image_path)

        self.ground_height = 90
        self.load_ground("assets/images/ground.png")

    def load_background(self, image_path):
        if image_path:
            try:
                resolved_path = resource_path(image_path)
                original_img = pygame.image.load(resolved_path).convert()
                self.image = pygame.transform.scale(original_img, (self.width, self.height))
            except pygame.error:
                self.create_placeholder()
        else:
            self.create_placeholder()

    def load_ground(self, ground_path):
        try:
            resolved_ground = resource_path(ground_path)
            original_ground = pygame.image.load(resolved_ground).convert_alpha()
            self.ground_image = pygame.transform.scale(original_ground, (self.width, self.ground_height))
            self.usa_ground_img = True
        except pygame.error:
            self.usa_ground_img = False

    def change_background(self, new_image_path):
        self.image_path = new_image_path
        self.load_background(new_image_path)

    def change_ground(self, new_ground_path):
        self.load_ground(new_ground_path)

    def create_placeholder(self):
        self.image = pygame.Surface((self.width, self.height))
        for y in range(self.height):
            r = int(135 - (y / self.height) * 40)
            g = int(206 - (y / self.height) * 40)
            b = int(235 - (y / self.height) * 10)
            pygame.draw.line(self.image, (r, g, b), (0, y), (self.width, y))

    def update(self):
        self.x1 -= self.speed
        self.x2 -= self.speed

        if self.x1 <= -self.width:
            self.x1 = self.width
        if self.x2 <= -self.width:
            self.x2 = self.width

    def draw(self, screen):
        screen.blit(self.image, (self.x1, 0))
        screen.blit(self.image, (self.x2, 0))

        if self.usa_ground_img:
            screen.blit(self.ground_image, (self.x1, self.height - self.ground_height))
            screen.blit(self.ground_image, (self.x2, self.height - self.ground_height))