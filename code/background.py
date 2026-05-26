#!/usr/bin/python
# -*- coding: utf-8 -*-
from code.entity import Entity
from code.const import WIN_WIDTH, ENTITY_SPEED 


class Background(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        
        self.rect.left = position[0]
        self.rect.top = position[1]
        self.position_x = float(self.rect.left)
        
    def move(self, ):
        self.position_x -= ENTITY_SPEED[self.name]
        self.rect.left = int(self.position_x)

        if self.rect.right <= 0:           
            self.position_x += 2 * self.rect.width
            self.rect.left = int(self.position_x)
        