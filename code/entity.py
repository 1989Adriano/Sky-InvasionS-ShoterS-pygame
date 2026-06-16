#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame
import code.const as const
from abc import ABC, abstractmethod


class Entity(ABC):
    # Class attributes with type hints for better IDE support and code quality
    name: str
    surf: pygame.Surface
    rect: pygame.Rect
    position_x: float
    position_y: float
    health: int
    max_health: int
    damage: int
    score: int
    last_dmg: str

    def __init__(self, name: str, position: tuple):
        """
        Initializes a generic game entity.
        
        :param name: The name of the entity, used for loading assets and retrieving stats.
        :param position: The initial (x, y) position of the entity on the screen.
        """
        self.name = name
        self.surf = pygame.image.load('./assets/' + name + '.png').convert_alpha()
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
        """
        Abstract method for defining the movement behavior of the entity.
        Must be implemented by subclasses.
        """
        pass

    def draw_health(self, window):
        """
        Draws a health bar above the entity if its max_health is greater than 0.
        
        :param window: The Pygame surface to draw the health bar on.
        """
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
