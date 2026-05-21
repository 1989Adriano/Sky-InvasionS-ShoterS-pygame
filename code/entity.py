#!/usr/bin/python
#imp -*- coding: utf-8 -*-
from abc import ABC, abstractmethod
import pygame.image
import pygame.transform
from code.const import WIN_WIDTH, WIN_HEIGHT

class Entity(ABC):
    def __init__(self, name: str, position: tuple):            
        # Updload original size img
        img_original = pygame.image.load('./asset/' + name + '.png').convert_alpha()

        self.name = name
        self.surf = pygame.transform.scale(img_original, (WIN_WIDTH, WIN_HEIGHT))
        self.rect = self.surf.get_rect(left=position[0], top=position[1])
        self.speed = 0


    @abstractmethod
    def move(self, ):     
        pass
