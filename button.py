import pygame

class button:
    def __init__ (self, shape):
        self.shape = shape
        self.mouse_position = pygame.mouse.get_pos()

    def hover(self):
        return(self.shape.collidepoint(self.mouse_position)) #see if cursor is hovering over the shape

    def onclick(self):
        pressed = False
        mouse_click = pygame.mouse.get_pressed()[0] #get mouse status

        if self.hover():
            if mouse_click == True:
                pressed = True

        if mouse_click == False:
            pressed = False

        return pressed