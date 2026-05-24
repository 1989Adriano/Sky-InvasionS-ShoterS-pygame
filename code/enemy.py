#!/usr/bin/python
# -*- coding: utf-8 -*-
from code.const import ENTITY_SPEED, ENTITY_SHOT_DELAY
from code.entity import Entity
import random


class Enemy(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        # Initialize with a random value to prevent enemies from firing simultaneously when spawning.
        self.shot_delay = random.randint(1, ENTITY_SHOT_DELAY.get(name, 100))

    def move(self):
        self.position_x -= ENTITY_SPEED[self.name]
        self.rect.centerx = int(self.position_x)
    
    def shot(self):
        self.shot_delay -= 1
        if self.shot_delay <= 0:
            self.shot_delay = ENTITY_SHOT_DELAY.get(self.name, 100)
            from code.entityFactory import EntityFactory
            return EntityFactory.get_entity(f'{self.name}Shot', position=(self.rect.left, self.rect.centery))
        return None
