#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame
import random
import sys

from code.entity import Entity
from code.entityFactory import EntityFactory
from code.const import C_BLACK, C_WHITE, EVENTY_ENEMY_SPAWN, MENU_OPTION, SPAWN_TIME_ENEMY, WIN_HEIGHT, C_CYAN, C_RED, STAGE_TIME
from code.entity_mediator import EntityMediator
from code.player import Player
from code.enemy import Enemy
from pygame.font import Font
from pygame import Surface, Rect


class Level:
    def __init__(self, window, name, game_mode):
        self.timeout = STAGE_TIME 
        self.window = window
        self.name = name
        self.game_mode = game_mode
        self.entity_list: list[Entity] = []
        self.entity_list.extend(EntityFactory.get_entity('stage1_pt'))
        self.entity_list.append(EntityFactory.get_entity('Player1'))

        if game_mode in [MENU_OPTION[1], MENU_OPTION[2]]:
            self.entity_list.append(EntityFactory.get_entity('Player2'))

        pygame.time.set_timer(EVENTY_ENEMY_SPAWN, SPAWN_TIME_ENEMY)


    def run(self):
        pygame.mixer_music.load(f'./asset/{self.name}.mp3')
        pygame.mixer.music.play(-1)
        clock = pygame.time.Clock()

        while True:
            dt = clock.tick(60) # fps of the game 
            self.timeout -= dt
            self.window.fill(C_BLACK)

            new_shots = []

            for ent in self.entity_list:
                self.window.blit(source=ent.surf, dest=ent.rect)
                ent.move()

                if isinstance(ent, (Player, Enemy)) and hasattr(ent, 'shot'):
                    shot = ent.shot()
                    if shot is not None:
                        new_shots.append(shot)
                if ent.name == 'Player1':
                    self.level_text(text_size=20, text=f'Player1 - Health: {ent.health} | - Score: {ent.score}', text_color=(C_CYAN), text_pos=(10, 20))
                if ent.name == 'Player2':
                    self.level_text(text_size=20, text=f'Player2 - Health: {ent.health} | - Score: {ent.score}', text_color=(C_RED), text_pos=(10, 35))
                        

            if new_shots:
                self.entity_list.extend(new_shots)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                
                if event.type == EVENTY_ENEMY_SPAWN:
                    choice_enemy = random.choice(['Enemy1', 'Enemy2'])               
                    self.entity_list.append(EntityFactory.get_entity(choice_enemy))

          
                
            # Printed text
            self.level_text(text_size=20, text=f'{self.name} - Timeout: {self.timeout / 1000 :.1f}s', text_color=(C_WHITE), text_pos=(10, 5))
            self.level_text(text_size=20, text=f'Fps: {clock.get_fps() :.0f}', text_color=(C_WHITE), text_pos=(10, WIN_HEIGHT - 20))
            self.level_text(text_size=20, text= f'Entidades: {len(self.entity_list)}', text_color=(C_WHITE), text_pos=(10, WIN_HEIGHT - 40))
            pygame.display.flip()
            EntityMediator.verify_collision(entity_list=self.entity_list)
            EntityMediator.verify_health(entity_list=self.entity_list)
            
    
    def level_text(self, text_size: int, text: str, text_color: tuple, text_pos: tuple):
        text_font: Font = pygame.font.SysFont(name="Lucida Sans Unicode", size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(left=text_pos[0], top=text_pos[1])
        self.window.blit(source=text_surf, dest=text_rect)
