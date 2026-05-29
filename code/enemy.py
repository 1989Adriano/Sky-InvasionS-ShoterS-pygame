#!/usr/bin/python
# -*- coding: utf-8 -*-
from code.const import ENTITY_SPEED, ENTITY_SHOT_DELAY, WIN_WIDTH, WIN_HEIGHT
from code.entity import Entity
import random


class Enemy(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        # Initialize float positions for smooth movement
        self.position_x = float(position[0])
        self.position_y = float(position[1])
        # Initialize with a random value to prevent enemies from firing simultaneously when spawning.
        self.shot_delay = random.randint(1, ENTITY_SHOT_DELAY.get(name, 100))
        self.direction_y = random.choice([-1, 1])

    def move(self):
        # Behavior: Sniper (Stops at 75% of the screen)
        if self.name == 'Enemy3':
            if self.rect.centerx > WIN_WIDTH * 0.75:
                self.position_x -= ENTITY_SPEED[self.name]
        
        # Behavior: Vertical/ZigZag (Enemies 4 and 5)
        elif self.name in ['Enemy4', 'Enemy5']:
            self.position_x -= ENTITY_SPEED[self.name]
            speed_y = ENTITY_SPEED[self.name] * (2 if self.name == 'Enemy5' else 1)
            self.position_y += speed_y * self.direction_y

        # Behavior: Standard (Linear)
        else:
            self.position_x -= ENTITY_SPEED[self.name]

        self.rect.centerx = int(self.position_x)
        self.rect.centery = int(self.position_y)

        # Handle vertical bounce with clamping to prevent jittering at boundaries
        if self.name in ['Enemy4', 'Enemy5']:
            if self.rect.bottom >= WIN_HEIGHT - 10:
                self.direction_y = -1
                self.position_y = (WIN_HEIGHT - 10) - self.rect.height / 2
                self.rect.centery = int(self.position_y)
            elif self.rect.top <= 60:
                self.direction_y = 1
                self.position_y = 60 + self.rect.height / 2
                self.rect.centery = int(self.position_y)
    
    def shot(self):
        self.shot_delay -= 1
        if self.shot_delay <= 0:
            self.shot_delay = ENTITY_SHOT_DELAY.get(self.name, 100)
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
        if self.rect.centerx > WIN_WIDTH * 0.8:
            self.position_x -= ENTITY_SPEED[self.name]
        
        self.position_y += ENTITY_SPEED[self.name] * 2 * self.direction_y
        self.rect.centerx = int(self.position_x)
        self.rect.centery = int(self.position_y)

        # Boss boundary check with clamping
        if self.rect.bottom >= WIN_HEIGHT - 60:
            self.direction_y = -1
            self.position_y = (WIN_HEIGHT - 60) - self.rect.height / 2
            self.rect.centery = int(self.position_y)
        elif self.rect.top <= 60:
            self.direction_y = 1
            self.position_y = 60 + self.rect.height / 2
            self.rect.centery = int(self.position_y)

    def shot(self):
        self.shot_delay -= 1
        if self.shot_delay <= 0:
            self.shot_delay = ENTITY_SHOT_DELAY.get(self.name, 100)
            # Boss fires two types of shots randomly
            shot_name = random.choice(['Enemy7Shot', 'Enemy8Shot'])
            from code.entityFactory import EntityFactory
            return EntityFactory.get_entity(shot_name, position=(self.rect.left, self.rect.centery))
        return None
