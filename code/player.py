#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame

from code.const import ENTITY_SPEED, WIN_HEIGHT, WIN_WIDTH, PLAYER_KEY_UP, PLAYER_KEY_DOWN, PLAYER_KEY_LEFT, PLAYER_KEY_RIGHT
from code.entity import Entity


class Player(Entity):
    def __init__(self, name:  str, position: tuple):
        super().__init__(name, position)
        
    

    def move(self, ):
        # Player movement controls using keyboard input(const.py)
        pressed_keys = pygame.key.get_pressed()        

        if pressed_keys[PLAYER_KEY_UP[self.name]] and self.rect.top > 0: # Move up
            self.rect.centery -= ENTITY_SPEED[self.name]

        if pressed_keys[PLAYER_KEY_DOWN[self.name]] and self.rect.bottom < WIN_HEIGHT: # Move down
            self.rect.centery += ENTITY_SPEED[self.name]

        if pressed_keys[PLAYER_KEY_LEFT[self.name]] and self.rect.left > 0: # Move left
            self.rect.centerx -= ENTITY_SPEED[self.name]

        if pressed_keys[PLAYER_KEY_RIGHT[self.name]] and self.rect.right < WIN_WIDTH: # Move right
            self.rect.centerx += ENTITY_SPEED[self.name]
       