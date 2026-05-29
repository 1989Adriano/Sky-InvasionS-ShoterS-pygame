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

    def move(self):
        self.position_x -= ENTITY_SPEED[self.name]
        self.rect.centerx = int(self.position_x)
        self.rect.centery = int(self.position_y)
    
    def shot(self):
        self.shot_delay -= 1
        if self.shot_delay <= 0:
            self.shot_delay = ENTITY_SHOT_DELAY.get(self.name, 100)
            from code.entityFactory import EntityFactory
            return EntityFactory.get_entity(f'{self.name}Shot', position=(self.rect.left, self.rect.centery))
        return None

class Enemy3(Enemy):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)

    def move(self):
        # Enemy 3: Advances up to 75% of the screen and stops to shoot (Sniper)
        if self.rect.centerx > WIN_WIDTH * 0.75:
            self.position_x -= ENTITY_SPEED[self.name]
            self.rect.centerx = int(self.position_x)
        # Ensure vertical position is always synced even when horizontal movement stops
        self.rect.centery = int(self.position_y)

class Enemy4(Enemy):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        self.direction_y = 1 # 1 for down, -1 for up

    def move(self):
        # Enemy 4: Sinusoidal movement (Vertical zigzag while advancing)
        self.position_x -= ENTITY_SPEED[self.name]
        self.position_y += ENTITY_SPEED[self.name] * self.direction_y
        self.rect.centerx = int(self.position_x)
        self.rect.centery = int(self.position_y)

        if self.rect.bottom >= WIN_HEIGHT:
            self.direction_y = -1
        elif self.rect.top <= 0:
            self.direction_y = 1

class Enemy5(Enemy):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        self.direction_y = random.choice([-1, 1])

    def move(self):
        # Enemy 5: Moves fast and changes vertical direction frequently
        self.position_x -= ENTITY_SPEED[self.name]
        self.position_y += (ENTITY_SPEED[self.name] * 2) * self.direction_y
        
        self.rect.centerx = int(self.position_x)
        self.rect.centery = int(self.position_y)

        if self.rect.bottom >= WIN_HEIGHT:
            self.direction_y = -1
        elif self.rect.top <= 0:
            self.direction_y = 1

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

        if self.rect.bottom >= WIN_HEIGHT - 50: self.direction_y = -1
        elif self.rect.top <= 50: self.direction_y = 1

    def shot(self):
        self.shot_delay -= 1
        if self.shot_delay <= 0:
            self.shot_delay = ENTITY_SHOT_DELAY.get(self.name, 100)
            # Boss fires two types of shots randomly
            shot_name = random.choice(['Enemy7Shot', 'Enemy8Shot'])
            from code.entityFactory import EntityFactory
            return EntityFactory.get_entity(shot_name, position=(self.rect.left, self.rect.centery))
        return None
