#!/usr/bin/python
# -*- coding: utf-8 -*-
import code.const as const
from code.entity import Entity


class Background(Entity):
    def __init__(self, name: str, position: tuple):
        """
        Initializes a Background entity.
        
        :param name: The name of the background element (e.g., 'stg1_p0').
        :param position: The initial (x, y) position of the background.
        """
        super().__init__(name, position)
        
    def move(self):
        """
        Moves the background horizontally and loops it when it goes off-screen,
        creating a continuous scrolling effect.
        """
        self.position_x -= const.ENTITY_SPEED[self.name]
        self.rect.centerx = int(self.position_x) # Updated by integer casting

        # Loop the background when it moves completely off-screen to the left
        if self.rect.right <= 0: 
            self.position_x += 2 * self.rect.width
            self.rect.centerx = int(self.position_x) # Recalculated position after loop
        