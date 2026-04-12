import pygame


class InputHandler:
    def __init__(self):
        self.time_passed = pygame.time.get_ticks()
        self.lmb_pressed = False
        self.rmb_pressed = False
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
                if not self.is_dragging:
                    self.lmb_pressed = True
                    self.is_dragging = True
                    if not self.top_left:
                        self.top_left = self.cur_mouse_pos

                    #deselect all
                    for unit in units:
                        unit.selected = False

                    #select the unit clicked on
                    for unit in units:
                        if unit.circle.collidepoint(self.cur_mouse_pos):
                            unit.selected = True
                            break

            #LMB pressed up
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                self.lmb_pressed = False
                self.is_dragging = False
                self.selection_box = None
                self.top_left = None

            #RMB pressed down
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
                self.move_dest = pygame.mouse.get_pos()
                for unit in units:
                    if unit.selected:
                        unit.target = self.move_dest

        return self.move_dest


    def update(self, units):
        button_pressed = pygame.mouse.get_pressed()
        if self.is_dragging and button_pressed[0]:
            length = self.cur_mouse_pos[0] - self.top_left[0]
            breadth = self.cur_mouse_pos[1] - self.top_left[1]
            self.selection_box = pygame.Rect(self.top_left, (length, breadth))
            self.selection_box.normalize()

            #selection
            for unit in units:
                if self.selection_box.width >= 5 and unit.circle.colliderect(self.selection_box):
                    unit.selected = True

    def draw(self, screen):
        if self.is_dragging:
            selection_surface = pygame.Surface(self.selection_box.size)
            selection_surface.set_alpha(60)
            selection_surface.fill((0, 255, 0))
            screen.blit(selection_surface, self.selection_box.topleft)
            pygame.draw.rect(screen, (0, 255, 0), self.selection_box, 1)