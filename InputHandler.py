import pygame


class InputHandler:
    DRAG_MIN_THRESHOLD = 3

    def __init__(self):
        self.time_passed = pygame.time.get_ticks()
        self.lmb_pressed = False
        self.rmb_pressed = False
        self.full_click_happened = False
        self.shift_pressed = False
        self.is_dragging = False
        self.cur_mouse_pos = None

        self.move_dest = None

        self.selection_box = None #rect object for drag-and-select box
        self.top_left = None #for top left point of selection box

    def handle_inputs(self, units, events):
        for event in events:
            self.cur_mouse_pos = pygame.mouse.get_pos()

            #LMB pressed down
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self.lmb_pressed = True
                self.is_dragging = True
                self.top_left = self.cur_mouse_pos

            #LMB pressed up
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                self.full_click_happened = True
                self.lmb_pressed = False

                # ---unit selection---
                for unit in units:
                    unit.selected = False #deselect all first

                for unit in units:
                    #if in selection box
                    if self.selection_box:
                        if self.selection_box.width >= InputHandler.DRAG_MIN_THRESHOLD and unit.circle.colliderect(self.selection_box):
                            unit.selected = True
                    #if only clicked on
                    elif unit.circle.collidepoint(pygame.mouse.get_pos()):
                        unit.selected = True
                        break
                self.is_dragging = False
                self.selection_box = None

            #RMB pressed down
            # ---movement---
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
                self.move_dest = pygame.mouse.get_pos()
                for unit in units:
                    if unit.selected:
                        unit.target = self.move_dest
        return self.move_dest


    def draw(self, screen):
        # ---selection box creation---
        if self.is_dragging:
            self.cur_mouse_pos = pygame.mouse.get_pos()
            length = self.cur_mouse_pos[0] - self.top_left[0]
            breadth = self.cur_mouse_pos[1] - self.top_left[1]
            if abs(length) >= InputHandler.DRAG_MIN_THRESHOLD:
                self.selection_box = pygame.Rect(self.top_left, (length, breadth))
                self.selection_box.normalize()

            # ---selection box drawing---
            if self.selection_box and self.selection_box.width >= InputHandler.DRAG_MIN_THRESHOLD:
                selection_surface = pygame.Surface(self.selection_box.size)
                selection_surface.set_alpha(60)
                selection_surface.fill((0, 255, 0))
                screen.blit(selection_surface, self.selection_box.topleft)
                pygame.draw.rect(screen, (0, 255, 0), self.selection_box, 1)
            else:
                self.selection_box = None