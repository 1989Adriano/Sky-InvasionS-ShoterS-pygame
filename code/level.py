#!/usr/bin/python
# -*- coding: utf-8 -*-
import sys
import pygame

from pygame.font import Font
from pygame import Surface, Rect
from code.entity import Entity
from code.entityFactory import EntityFactory
from code.const import COLOR_TEXT_MENU, COLOR_WHITE, WIN_WIDTH, WIN_HEIGHT



class Level:
    def __init__(self, window, name, game_mode):      
        self.window = window
        self.name = name
        self.game_mode = game_mode        
        self.entity_list: list[Entity] = []
        self.entity_list.extend(EntityFactory.get_entity('stage1_pt'))
        self.timeout = 40000
        
    def run(self, ):
        pygame.mixer_music.load(f'./asset/{self.name}.mp3')
        pygame.mixer.music.play(-1)
        clock = pygame.time.Clock()

        while True:
            clock.tick(40) # fps do jogo
            self.window.fill(COLOR_TEXT_MENU)
            for ent in self.entity_list:
                self.window.blit(source=ent.surf, dest=ent.rect)
                ent.move()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            self.level_text(text_size=20, text=f'{self.name} - Timeout: {self.timeout / 1000 :.1f}s', text_color=(COLOR_WHITE), text_pos=(10, 5))
            self.level_text(text_size=20, text=f'fps: {clock.get_fps() :.0f}', text_color=(COLOR_WHITE), text_pos=(10, WIN_HEIGHT - 20))
            self.level_text(text_size=20, text= f'entidades: {len(self.entity_list)}', text_color=(COLOR_WHITE), text_pos=(10, WIN_HEIGHT - 50))           

            pygame.display.flip()
        
    
    def level_text(self, text_size: int, text: str, text_color: tuple, text_pos: tuple):
        text_font: Font = pygame.font.SysFont(name="Lucida Sans Unicode", size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(left=text_pos[0], top=text_pos[1])
        self.window.blit(source=text_surf, dest=text_rect)

