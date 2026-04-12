# Author: Mayukh Intesar Islam
# First project on GitHub, hope it goes well. Will push next when I have a good enough simulation code

import pygame
from Unit import Unit
from InputHandler import InputHandler

def main():
    pygame.init()

    #setting up window
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption(" aisim")
    icon = pygame.image.load("aisim.png")
    pygame.display.set_icon(icon)
    clock = pygame.time.Clock()

    units = [
        Unit(100, 200, (0, 255, 0), 4),
        Unit(367, 250, (0, 255, 0), 2),
        Unit(700, 460, (0, 255, 0), 2)
    ]
    input_handler = InputHandler()
    running = True

    #main loop
    while running:
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                running = False

        #draw and update screen
        screen.fill((0, 0, 0))
        move_dest = input_handler.handle_inputs(units,events)
        input_handler.update(units)

        #movement
        if move_dest:
            for unit in units:
                if unit.target:
                    unit.move(unit.target[0], unit.target[1])

        for unit in units:
            unit.draw(screen)

        input_handler.draw(screen)
        pygame.display.update()
        input_handler.draw(screen)
        clock.tick(60)

if __name__ == "__main__":
    main()


# mii_sunset