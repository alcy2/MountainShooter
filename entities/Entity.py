import pygame
import sys
import os


def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


class Entity(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, image_path=None, color=(255, 0, 0)):
        super().__init__()
        self.width = width
        self.height = height
        self.color = color

        if image_path:
            try:
                resolved_path = resource_path(image_path)
                original_image = pygame.image.load(resolved_path).convert_alpha()
                self.image = pygame.transform.scale(original_image, (width, height))
            except pygame.error:
                self.create_placeholder()
        else:
            self.create_placeholder()

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def create_placeholder(self):
        self.image = pygame.Surface((self.width, self.height))
        self.image.fill(self.color)

    def update(self):
        pass

    def draw(self, screen):
        screen.blit(self.image, self.rect)