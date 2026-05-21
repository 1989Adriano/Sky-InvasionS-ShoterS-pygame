#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame

from code.const import ENTITY_SPEED, WIN_HEIGHT, WIN_WIDTH, PLAYER_KEY_UP, PLAYER_KEY_DOWN, PLAYER_KEY_LEFT, PLAYER_KEY_RIGHT, PLAYER_KEY_SHOOT, ENTITY_SHOT_DELAY
from code.entity import Entity


class Player(Entity):
    def __init__(self, name:  str, position: tuple):
        super().__init__(name, position)
        self.shot_delay = ENTITY_SHOT_DELAY[self.name]

    

    def move(self):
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
        pass

    def shoot(self):
        self.shot_delay -= 1 
        
        press_keys = pygame.key.get_pressed()
        if press_keys[PLAYER_KEY_SHOOT[self.name]]:
            if self.shot_delay <= 0:
                self.shot_delay = ENTITY_SHOT_DELAY[self.name]                
                from code.entityFactory import EntityFactory                
                return EntityFactory.get_entity(f'{self.name}Shoot', position=(self.rect.right, self.rect.centery))
        
        if self.shot_delay < 0:
            self.shot_delay = 0
            
        return None
    