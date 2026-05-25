#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame
import random
import sys

from code.entity import Entity
from code.entityFactory import EntityFactory
from code.const import C_BLACK, C_WHITE, C_YELLOW, EVENTY_ENEMY_SPAWN, MENU_OPTION, SPAWN_TIME_ENEMY, WIN_HEIGHT, WIN_WIDTH, C_CYAN, C_RED, STAGE_TIME, EVENTY_TIMEOUT, TIMEOUT_STEP, GAME_KEY_PAUSE
from code.entity_mediator import EntityMediator
from code.player import Player
from code.enemy import Enemy
from pygame.font import Font
from pygame import Surface, Rect


class Level:
    def __init__(self, window: Surface, name: str, game_mode: str, player_score: list[int]):
        self.timeout = STAGE_TIME
        self.window = window
        self.name = name
        self.game_mode = game_mode
        self.entity_list: list[Entity] = []
        self.entity_list.extend(EntityFactory.get_entity(self.name + '_pt'))
        player = EntityFactory.get_entity('Player1')
        player.score = player_score[0]
        self.entity_list.append(player)

        if game_mode in [MENU_OPTION[1], MENU_OPTION[2]]:
            player = EntityFactory.get_entity('Player2')
            player.score = player_score[1]
            self.entity_list.append(player)

        # Progression rule: The spawn interval decreases by 1 second each level.
        # Extracts the number from the name (e.g., "Level2" -> 2) and applies the reduction.
        level_number = int(self.name.replace('Level', ''))
        current_spawn_time = max(1000, SPAWN_TIME_ENEMY - (level_number - 1) * 1000)
        pygame.time.set_timer(EVENTY_ENEMY_SPAWN, current_spawn_time)
        
        pygame.time.set_timer(EVENTY_TIMEOUT, TIMEOUT_STEP)
        self.font = pygame.font.SysFont(name="Lucida Sans Unicode", size=20)


    def run(self, player_score: list[int]):
        pygame.mixer.music.load(f'./asset/{self.name}.mp3')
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
                
                # Atualize the global score in real time
                if ent.name == 'Player1':
                    player_score[0] = ent.score
                    self.level_text(text_size=20, text=f'Player1 - Health: {ent.health} | - Score: {ent.score}', text_color=(C_CYAN), text_pos=(10, 20))
                if ent.name == 'Player2':
                    player_score[1] = ent.score
                    self.level_text(text_size=20, text=f'Player2 - Health: {ent.health} | - Score: {ent.score}', text_color=(C_RED), text_pos=(10, 35))
                        

            if new_shots:
                self.entity_list.extend(new_shots)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == GAME_KEY_PAUSE or event.key == pygame.K_ESCAPE:
                        self.pause()
                        clock.tick()  # Reinicia o clock para evitar saltos no tempo (timeout)
                
                if event.type == EVENTY_ENEMY_SPAWN:
                    level_number = int(self.name.replace('Level', ''))
                    spawn_list = ['Enemy1', 'Enemy2']
                    if level_number >= 3:
                        spawn_list.append('Enemy3')
                    if level_number >= 4:
                        spawn_list.append('Enemy4')
                    if level_number >= 5:
                        spawn_list.append('Enemy5')
                    
                    choice_enemy = random.choice(spawn_list)
                    self.entity_list.append(EntityFactory.get_entity(choice_enemy))

                if event.type == EVENTY_TIMEOUT:
                    if self.timeout <= 0:
                        return True                            
     
            # Verifying if some Player yet exist in the game(out loop events)
            found_player = False
            for ent in self.entity_list:
                if isinstance(ent, Player):
                    found_player = True
                    break

            if not found_player:
                return False            

            # Printed text Layout
            self.level_text(text_size=20, text=f'{self.name} - Timeout: {self.timeout / 1000 :.1f}s', text_color=(C_WHITE), text_pos=(10, 5))
            self.level_text(text_size=20, text=f'Fps: {clock.get_fps() :.0f}', text_color=(C_WHITE), text_pos=(10, WIN_HEIGHT - 20))
            self.level_text(text_size=20, text= f'Entidades: {len(self.entity_list)}', text_color=(C_WHITE), text_pos=(10, WIN_HEIGHT - 40))
            pygame.display.flip()
            EntityMediator.verify_collision(entity_list=self.entity_list)
            EntityMediator.verify_health(entity_list=self.entity_list)
            
    def pause(self):
        pygame.mixer.music.pause()
        pause_font = pygame.font.SysFont(name="Lucida Sans Unicode", size=80)
        text_surf = pause_font.render('PAUSED', True, C_YELLOW).convert_alpha()
        text_rect = text_surf.get_rect(center=(WIN_WIDTH // 2, WIN_HEIGHT // 2))
        self.window.blit(text_surf, text_rect)
        pygame.display.flip()

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == GAME_KEY_PAUSE or event.key == pygame.K_ESCAPE:
                        pygame.mixer.music.unpause()
                        return
            pygame.time.delay(100)
    
    def level_text(self, text_size: int, text: str, text_color: tuple, text_pos: tuple):
        text_surf: Surface = self.font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(left=text_pos[0], top=text_pos[1])
        self.window.blit(source=text_surf, dest=text_rect)
