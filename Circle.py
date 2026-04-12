#Used for shape of all units

import pygame


class Circle:
    def __init__(self, x, y, radius, color):
        self.center = [float(x), float(y)]
        self.radius = float(radius)
        self.color = color

    def collidepoint(self, point):
        px, py = float(point[0]), float(point[1])
        cx, cy = self.center
        distance = (px - cx) ** 2 + (py - cy) ** 2
        return distance <= self.radius ** 2

    def colliderect(self, rect):
        up = pygame.Rect.collidepoint(rect, self.center[0], self.center[1] + self.radius)
        down = pygame.Rect.collidepoint(rect, self.center[0], self.center[1] - self.radius)
        left = pygame.Rect.collidepoint(rect, self.center[0] - self.radius, self.center[1])
        right = pygame.Rect.collidepoint(rect, self.center[0] + self.radius, self.center[1])
        return up or down or left or right

    def move(self, dest):
        self.center = [float(dest[0]), float(dest[1])]

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, self.center, self.radius)