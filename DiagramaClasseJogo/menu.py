#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame.image
import pygame.transform
from DiagramaClasseJogo.const import WIN_HEIGHT

class Menu:
    def __init__(self, window):
        self.window = window
        img_original = pygame.image.load("asset/menu.jpg")
        
        # 2. Pega a largura da janela atual e usa o WIN_HEIGHT para a altura
        size_window = self.window.get_width()
        
        # 3. Redimensiona usando a sua constante WIN_HEIGHT
        self.surf = pygame.transform.scale(img_original, (size_window, WIN_HEIGHT))
        
        self.rect = self.surf.get_rect(left=0, top=0)


    def run(self, ):
        self.window.blit(source=self.surf, dest=self.rect)
        pygame.display.flip()
        pass
