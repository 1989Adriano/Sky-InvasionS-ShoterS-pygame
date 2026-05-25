#!/usr/bin/python
# -*- coding: utf-8 -*-
from abc import ABC, abstractmethod
import pygame.image
from code.const import  ENTITY_HEALTH, ENTITY_DAMAGE, ENTITY_SCORE


class Entity(ABC):
    def __init__(self, name: str, position: tuple):
        self.name = name
        try:
            self.surf = pygame.image.load('./asset/' + name + '.png').convert_alpha()
        except FileNotFoundError:
            if name == 'Player2Shot':
                self.surf = pygame.image.load('./asset/Player1Shot.png').convert_alpha()
            elif 'stage5' in name:
                # Fallback: Se não encontrar imagens do Stage 5, tenta usar as do Stage 4
                fallback_name = name.replace('stage5', 'stage4')
                print(f"Aviso: {name} não encontrado, usando {fallback_name} como reserva.")
                self.surf = pygame.image.load('./asset/' + fallback_name + '.png').convert_alpha()
            elif 'Enemy5' in name:
                # Fallback: Se não encontrar imagens do Enemy 5, tenta usar as do Enemy 4
                fallback_name = name.replace('Enemy5', 'Enemy4')
                print(f"Aviso: {name} não encontrado, usando {fallback_name} como reserva.")
                self.surf = pygame.image.load('./asset/' + fallback_name + '.png').convert_alpha()
            else:
                raise
        self.rect = self.surf.get_rect(left=position[0], top=position[1])
        self.position_x = float(self.rect.centerx)
        self.position_y = float(self.rect.centery)
        self.speed = 0
        self.health = ENTITY_HEALTH.get(self.name, 0)
        self.damage = ENTITY_DAMAGE.get(self.name, 0)
        self.score = ENTITY_SCORE.get(self.name, 0)
        self.last_dmg = 'None'


    @abstractmethod
    def move(self):     
        pass
