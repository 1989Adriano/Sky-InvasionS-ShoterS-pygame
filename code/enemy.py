#!/usr/bin/python
# -*- coding: utf-8 -*-
from code.const import ENTITY_SPEED, WIN_WIDTH
from code.entity import Entity
from code.enemy_shot import EnemyShoot
import random


class Enemy(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)

    def move(self):
        self.rect.centerx -= ENTITY_SPEED[self.name]
    
    def shoot(self):        
        if random.randint(1, 50) == 1:            
            from code.entityFactory import EntityFactory            
   
            return EntityFactory.get_entity(f'{self.name}Shoot', position=(self.rect.left, self.rect.centery))
        return None

