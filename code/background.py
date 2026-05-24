#!/usr/bin/python
# -*- coding: utf-8 -*-
from code.entity import Entity
from code.const import WIN_WIDTH, ENTITY_SPEED 


class Background(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        
        self.rect.left = position[0]
        self.rect.top = position[1]
        
    def move(self, ):
        self.rect.centerx -= ENTITY_SPEED[self.name] # Stage Speed
        if self.rect.right < 0:
            # Get the error (how many pixels has passed after 0)
            erro_pixels = self.rect.right 
            
            # Reposition and paste onto the other image, applying -1 to overlap slightly and eliminate the gap
            self.rect.left = WIN_WIDTH + erro_pixels - 1
        