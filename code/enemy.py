#!/usr/bin/python
# -*- coding: utf-8 -*-
from code.const import ENTITY_SPEED, ENTITY_SHOT_DELAY, WIN_WIDTH, WIN_HEIGHT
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

class Enemy3(Enemy):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)

    def move(self):
        # Inimigo 3: Avança até 75% da tela e para para atirar (Sniper)
        if self.rect.centerx > WIN_WIDTH * 0.75:
            self.position_x -= ENTITY_SPEED[self.name]
            self.rect.centerx = int(self.position_x)

class Enemy4(Enemy):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        self.direction_y = 1 # 1 para baixo, -1 para cima

    def move(self):
        # Inimigo 4: Movimento senoidal (Zigue-zague vertical enquanto avança)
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
        # Inimigo 5: Movimenta-se rápido e muda de direção vertical frequentemente
        self.position_x -= ENTITY_SPEED[self.name]
        self.position_y += (ENTITY_SPEED[self.name] * 2) * self.direction_y
        
        self.rect.centerx = int(self.position_x)
        self.rect.centery = int(self.position_y)

        if self.rect.bottom >= WIN_HEIGHT:
            self.direction_y = -1
        elif self.rect.top <= 0:
            self.direction_y = 1
