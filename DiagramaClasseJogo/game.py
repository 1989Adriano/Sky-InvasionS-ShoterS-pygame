#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame
from DiagramaClasseJogo.menu import Menu


class Game:
    def __init__(self):
        # Start System
        pygame.init()
        # Size Scream/Window
        self.window = pygame.display.set_mode(size=(1200, 700))


    def run(self, ):
        # Looping Menu Window
        while True:
            menu = Menu(self.window)
            menu.run()
            pass

            # # Check for all events
            # for event in pygame.event.get():
            #     if event.type == pygame.QUIT:
            #         pygame.quit() # close window
            #         quit() # end pygame
