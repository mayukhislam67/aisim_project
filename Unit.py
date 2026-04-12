import pygame
from Circle import Circle

class Unit:
    DEFAULT_WIDTH = 20
    DEFAULT_HEIGHT = 20
    DEFAULT_HEALTH = 100
    DEFAULT_RADIUS = 10

    def __init__(self, x, y, color, speed):
        self.x = x
        self.y = y
        self.pos = pygame.math.Vector2(x, y) #vector position
        self.target = None

        #Rect object for showing if unit is selected
        self.rect = pygame.Rect(x-Unit.DEFAULT_WIDTH/2, y-Unit.DEFAULT_HEIGHT/2, Unit.DEFAULT_WIDTH, Unit.DEFAULT_HEIGHT)

        #Circle object for collision detection, selection and others
        self.circle = Circle(x, y, Unit.DEFAULT_RADIUS, color)

        self.health = Unit.DEFAULT_HEALTH
        self.color = color
        self.speed = speed
        self.selected = False

        self.controlled_by_ai = False

    def move(self, target_x, target_y):
        target_pos = pygame.math.Vector2(target_x, target_y)
        distance = self.pos.distance_to(target_pos)

        #move or teleport depending on distance
        if distance <= self.speed:
            self.pos = target_pos
        else:
            self.pos = self.pos.move_towards(target_pos, self.speed)
        self.rect.center = (int(self.pos.x), int(self.pos.y)) #update rect associated with unit
        self.circle.center = (int(self.pos.x), int(self.pos.y))

    def draw(self, screen):
        if self.selected:
            pygame.draw.rect(screen, (255, 255, 255), self.rect.inflate(10, 10), 2)
        self.circle.draw(screen)
