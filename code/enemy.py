#!/usr/bin/python
# -*- coding: utf-8 -*-
import code.const as const
from code.entity import Entity
import random


class Enemy(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        # Initialize with a random value to prevent enemies from firing simultaneously when spawning.
        self.shot_delay = random.randint(1, const.ENTITY_SHOT_DELAY.get(name, 100))
        self.direction_y = random.choice([-1, 1])

    def move(self):
        # Horizontal Movement
        if self.name == 'Enemy3':
            # Sniper stops advancing when reaching 75% of the screen
            if self.rect.centerx > const.WIN_WIDTH * 0.75:
                self.position_x -= const.ENTITY_SPEED[self.name]
        else:
            # Other enemies advance linearly
            self.position_x -= const.ENTITY_SPEED[self.name]

        # Vertical Movement for Sniper (3) and ZigZags (4 and 5)
        if self.name in ['Enemy3', 'Enemy4', 'Enemy5']:
            speed_y = const.ENTITY_SPEED[self.name] * (2 if self.name == 'Enemy5' else 1)
            self.position_y += speed_y * self.direction_y

        self.rect.centerx = int(self.position_x)
        self.rect.centery = int(self.position_y)

        # Border lock (Clamping) and Rebound for enemies moving on the Y axis
        if self.name in ['Enemy3', 'Enemy4', 'Enemy5']:
            if self.rect.bottom >= const.WIN_HEIGHT - (10 * const.WIN_SCALE):
                self.direction_y = -1
                self.position_y = (const.WIN_HEIGHT - (10 * const.WIN_SCALE)) - self.rect.height / 2 - int(1 * const.WIN_SCALE) # Move slightly inside
                self.rect.centery = int(self.position_y)
            elif self.rect.top <= (60 * const.WIN_SCALE):
                self.direction_y = 1
                self.position_y = (60 * const.WIN_SCALE) + self.rect.height / 2 + int(1 * const.WIN_SCALE) # Move slightly inside
                self.rect.centery = int(self.position_y)
    
    def shot(self):
        self.shot_delay -= 1
        if self.shot_delay <= 0:
            self.shot_delay = const.ENTITY_SHOT_DELAY.get(self.name, 100)
            from code.entityFactory import EntityFactory
            return EntityFactory.get_entity(f'{self.name}Shot', position=(self.rect.left, self.rect.centery))
        return None

#
class Enemy8(Enemy):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        self.direction_y = 1

    def move(self):
        # Boss stays on the right side moving up and down
        if self.rect.centerx > const.WIN_WIDTH * 0.8:
            self.position_x -= const.ENTITY_SPEED[self.name]
        
        self.position_y += const.ENTITY_SPEED[self.name] * 2 * self.direction_y
        self.rect.centerx = int(self.position_x)
        self.rect.centery = int(self.position_y)

        # Boss boundary check with clamping
        if self.rect.bottom >= const.WIN_HEIGHT - (60 * const.WIN_SCALE):
            self.direction_y = -1
            self.position_y = (const.WIN_HEIGHT - (60 * const.WIN_SCALE)) - self.rect.height / 2 - int(1 * const.WIN_SCALE)
            self.rect.centery = int(self.position_y)
        elif self.rect.top <= (60 * const.WIN_SCALE):
            self.direction_y = 1
            self.position_y = (60 * const.WIN_SCALE) + self.rect.height / 2 + int(1 * const.WIN_SCALE)
            self.rect.centery = int(self.position_y)

    def shot(self):
        self.shot_delay -= 1
        if self.shot_delay <= 0:
            self.shot_delay = const.ENTITY_SHOT_DELAY.get(self.name, 100)
            # Boss fires two types of shots randomly
            shot_name = random.choice(['Enemy7Shot', 'Enemy8Shot'])
            from code.entityFactory import EntityFactory
            return EntityFactory.get_entity(shot_name, position=(self.rect.left, self.rect.centery))
        return None
