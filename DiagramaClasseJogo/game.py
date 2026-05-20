#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame
from DiagramaClasseJogo.menu import Menu
from DiagramaClasseJogo.const import WIN_WIDTH, WIN_HEIGHT


class Game:
    def __init__(self):
        # Start System
        pygame.init()
        # Size Scream/Window
        self.window = pygame.display.set_mode(size=(WIN_WIDTH, WIN_HEIGHT))


    def run(self, ):     

        # Looping Menu Window
        while True:
            menu = Menu(self.window)
            menu.run()
            pass

           
