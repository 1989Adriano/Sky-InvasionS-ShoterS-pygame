#!/usr/bin/python
#imp -*- coding: utf-8 -*-
from abc import ABC, abstractmethod
import pygame.image
import pygame.transform
from code.const import WIN_WIDTH, WIN_HEIGHT

class Entity(ABC):
    def __init__(self, name: str, position: tuple):
        self.name = name
        
        # Updload original size img
        img_original = pygame.image.load('./asset/' + name + '.png')  
       
        
        # Redimention scale window
        self.surf = pygame.transform.scale(img_original, (WIN_WIDTH, WIN_HEIGHT))
        
        # Cria o rect baseado na nova imagem já redimensionada
        self.rect = self.surf.get_rect(left=position[0], top=position[1])
        self.speed = 0


    @abstractmethod
    def move(self, ):        
        pass




