#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame
import code.const as const
from code.entity import Entity


class Player(Entity):
    def __init__(self, name:  str, position: tuple):
        """
        Initializes a Player entity.
        
        :param name: The name of the player (e.g., 'Player1', 'Player2').
        :param position: The initial (x, y) position of the player.
        """
        super().__init__(name, position)
        self.shot_delay = const.ENTITY_SHOT_DELAY[self.name]    

    def move(self):
        """
        Handles player movement based on keyboard input, respecting screen boundaries.
        """
        # Player movement controls using keyboard input(const.py)
        pressed_keys = pygame.key.get_pressed()        

        if pressed_keys[const.PLAYER_KEY_UP[self.name]] and self.rect.top > 60 * const.WIN_SCALE: # Move up
            self.position_y -= const.ENTITY_SPEED[self.name]

        if pressed_keys[const.PLAYER_KEY_DOWN[self.name]] and self.rect.bottom < const.WIN_HEIGHT - (10 * const.WIN_SCALE): # Move down
            self.position_y += const.ENTITY_SPEED[self.name]

        if pressed_keys[const.PLAYER_KEY_LEFT[self.name]] and self.rect.left > 0: # Move left
            self.position_x -= const.ENTITY_SPEED[self.name]

        if pressed_keys[const.PLAYER_KEY_RIGHT[self.name]] and self.rect.right < const.WIN_WIDTH: # Move right
            self.position_x += const.ENTITY_SPEED[self.name]

        self.rect.centerx = int(self.position_x)
        self.rect.centery = int(self.position_y)

    def shot(self):
        """
        Checks if the player's shot key is pressed and if the shot delay has passed.
        
        :return: A new PlayerShot entity if a shot is fired, otherwise None.
        """
        self.shot_delay -= 1 
        
        press_keys = pygame.key.get_pressed()
        if press_keys[const.PLAYER_KEY_SHOT[self.name]]:
            if self.shot_delay <= 0:
                self.shot_delay = const.ENTITY_SHOT_DELAY[self.name]                
                from code.entityFactory import EntityFactory                
                return EntityFactory.get_entity(f'{self.name}Shot', position=(self.rect.right, self.rect.centery + int(10 * const.WIN_SCALE)))
        return None
    