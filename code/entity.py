#!/usr/bin/python
# -*- coding: utf-8 -*-
from abc import ABC, abstractmethod
import pygame
import code.const as const


class Entity(ABC):
    def __init__(self, name: str, position: tuple):
        self.name = name
        self.surf = pygame.image.load('./asset/' + name + '.png').convert_alpha()
        # Resize image based on current scale
        width = int(self.surf.get_width() * const.WIN_SCALE)
        height = int(self.surf.get_height() * const.WIN_SCALE)
        self.surf = pygame.transform.scale(self.surf, (width, height))

        self.rect = self.surf.get_rect(left=position[0], top=position[1])
        self.position_x = float(self.rect.centerx)
        self.position_y = float(self.rect.centery)
        self.health = const.ENTITY_HEALTH.get(self.name, 0)
        self.max_health = self.health
        self.damage = const.ENTITY_DAMAGE.get(self.name, 0)
        self.score = const.ENTITY_SCORE.get(self.name, 0)
        self.last_dmg = 'None'

    @abstractmethod
    def move(self):     
        pass

    def draw_health(self, window):
        if self.max_health > 0:
            # Base bar dimensions
            bar_width = 50 * const.WIN_SCALE
            bar_height = 5 * const.WIN_SCALE
            
            # Position above entity
            pos_x = self.rect.centerx - (bar_width / 2)
            pos_y = self.rect.top - (10 * const.WIN_SCALE)
            
            # Health ratio
            health_ratio = self.health / self.max_health
            
            # Bar drawing (Red background, Green health)
            pygame.draw.rect(window, (255, 0, 0), (pos_x, pos_y, bar_width, bar_height))
            pygame.draw.rect(window, (0, 255, 0), (pos_x, pos_y, bar_width * health_ratio, bar_height))
