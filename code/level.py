#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame
import random
import sys
import code.const as const
from code.entity import Entity
from code.entityFactory import EntityFactory
from code.entity_mediator import EntityMediator
from code.player import Player
from code.enemy import Enemy
from pygame.font import Font
from pygame import Surface, Rect


class Level:
    def __init__(self, window: Surface, name: str, game_mode: str, player_score: list[int]):
        """
        Initializes a game level, setting up entities, timers, and sounds.
        
        :param window: The Pygame surface where the level will be drawn.
        :param name: The name of the level (e.g., 'Level1').
        :param game_mode: The current game mode (e.g., 'NEW GAME 1P').
        :param player_score: A list containing the scores of Player 1 and Player 2.
        """
        self.timeout = const.STAGE_TIME
        self.window = window
        self.name = name
        self.game_mode = game_mode
        self.entity_list: list[Entity] = []
        self.entity_list.extend(EntityFactory.get_entity(self.name + '_pt'))
        player = EntityFactory.get_entity('Player1')
        player.score = player_score[0]
        self.entity_list.append(player)

        if game_mode in [const.MENU_OPTION[1], const.MENU_OPTION[2]]:
            player = EntityFactory.get_entity('Player2')
            player.score = player_score[1]
            self.entity_list.append(player)

        # Smoother progression rule:
        level_number = int(self.name.replace('Level', ''))

        if level_number == 7:
            # Level 7 is Boss only, stop regular spawns and add Boss
            pygame.time.set_timer(const.EVENTY_ENEMY_SPAWN, 0)
            self.entity_list.append(EntityFactory.get_entity('Enemy8'))
        else:
            # Decreases by 600ms per level with a 2-second floor to keep it playable
            current_spawn_time = max(2000, const.SPAWN_TIME_ENEMY - (level_number - 1) * 600)
            pygame.time.set_timer(const.EVENTY_ENEMY_SPAWN, current_spawn_time)
        
        pygame.time.set_timer(const.EVENTY_TIMEOUT, const.TIMEOUT_STEP)
        self.font = pygame.font.SysFont(name="Lucida Sans Unicode", size=const.FONT_SIZE_HUD_FPS)
        self.font_hud = pygame.font.SysFont(name="Lucida Sans Unicode", size=const.FONT_SIZE_HUD_TEXT)
        
        # Load shot sounds for players 1 and 2
        self.p1_shot_sound = pygame.mixer.Sound('./assets/p1_shot.ogg')
        self.p1_shot_sound.set_volume(const.SFX_VOLUME)
        self.p2_shot_sound = pygame.mixer.Sound('./assets/p2_shot.ogg')
        self.p2_shot_sound.set_volume(const.SFX_VOLUME)


    def run(self, player_score: list[int]):
        """
        Runs the main game loop for the current level, handling entity movement,
        collisions, events, and HUD updates.
        
        :param player_score: A list containing the scores of Player 1 and Player 2.
        :return: True if the level is completed successfully, False if the player loses or returns to menu.
        """
        # Draws the initial level scenario (background and players) before displaying text
        self.window.fill(const.C_BLACK)
        for ent in self.entity_list:
            self.window.blit(source=ent.surf, dest=ent.rect)

        # Formats level text (e.g., from 'Level1' to 'STAGE 1')
        stage_text = self.name.upper().replace('LEVEL', 'STAGE ')
        stage_font = pygame.font.SysFont(name="Lucida Sans Unicode", size=const.FONT_SIZE_STAGE) # Doubled font size for stage title
        text_surf: Surface = stage_font.render(stage_text, True, const.C_WHITE).convert_alpha()
        text_rect: Rect = text_surf.get_rect(center=(const.WIN_WIDTH // 2, const.WIN_HEIGHT // 2))
        self.window.blit(source=text_surf, dest=text_rect)
        pygame.display.flip() # Updates the screen to show text
        pygame.time.delay(2000) # Keeps text on screen for 2 seconds

        pygame.mixer.music.load(f'./assets/{self.name}.mp3')
        pygame.mixer.music.play(-1)
        clock = pygame.time.Clock()

        while True:
            dt = clock.tick(60) # fps of the game 
            self.timeout -= dt
            self.window.fill(const.C_BLACK)

            p1_health, p1_score = 0, player_score[0]
            p2_health, p2_score = 0, player_score[1]
            new_shots = []

            for ent in self.entity_list:
                self.window.blit(source=ent.surf, dest=ent.rect)
                ent.draw_health(self.window)
                ent.move()

                if isinstance(ent, (Player, Enemy)) and hasattr(ent, 'shot'):
                    shot = ent.shot()
                    if shot is not None:
                        new_shots.append(shot)
                        # Plays the corresponding sound if the entity is one of the players
                        if ent.name == 'Player1':
                            self.p1_shot_sound.play()
                        elif ent.name == 'Player2':
                            self.p2_shot_sound.play()
                
                if ent.name == 'Player1':
                    p1_health, p1_score = ent.health, ent.score
                    player_score[0] = ent.score
                if ent.name == 'Player2':
                    p2_health, p2_score = ent.health, ent.score
                    player_score[1] = ent.score                        

            if new_shots:
                self.entity_list.extend(new_shots)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == const.GAME_KEY_PAUSE or event.key == pygame.K_ESCAPE:
                        if self.pause():
                            return False
                        clock.tick()
                
                if event.type == const.EVENTY_ENEMY_SPAWN:
                    level_number = int(self.name.replace('Level', ''))
                    spawn_list = ['Enemy1', 'Enemy2']
                    if level_number >= 3:
                        spawn_list.append('Enemy3')
                    if level_number >= 4:
                        spawn_list.append('Enemy4')
                    if level_number >= 5:
                        spawn_list.append('Enemy5')
                    if level_number >= 6:
                        spawn_list.append('Enemy6')
                    
                    choice_enemy = random.choice(spawn_list)
                    self.entity_list.append(EntityFactory.get_entity(choice_enemy))

                if event.type == const.EVENTY_TIMEOUT:
                    if self.timeout <= 0:
                        if self.name == 'Level7':
                            return False # if time final boss, player lose.
                        return True # stages dont not boss go at final time.
     
            # Verifying if some Player yet exist in the game(out loop events)
            found_player = False
            for ent in self.entity_list:
                if isinstance(ent, Player):
                    found_player = True
                    break

            if not found_player:
                return False            

            # Displaying 'STAGE' instead of 'Level' in HUD for consistency
            # Player 1 Health and Score (centered left of the main center)
            self.level_text(f'P1 Health: {p1_health} | Score: {p1_score}', const.C_CYAN, (const.HUD_POS_P1, const.HUD_POS_Y), use_hud_font=True, center=True)
            # Stage Time (main center)
            self.level_text(f'{self.name.upper().replace("LEVEL", "STAGE ")} - Time: {self.timeout / 1000 :.1f}s', const.C_YELLOW, (const.HUD_POS_TIME, const.HUD_POS_Y), use_hud_font=True, center=True)
            # Player 2 Health and Score (centered right of the main center)
            if self.game_mode != const.MENU_OPTION[0]: # If not 1-Player mode
                self.level_text(f'P2 Health: {p2_health} | Score: {p2_score}', const.C_RED, (const.HUD_POS_P2, const.HUD_POS_Y), use_hud_font=True, center=True)

            self.level_text(f'Fps: {clock.get_fps() :.0f}', const.C_WHITE, (int(10 * const.WIN_SCALE), const.WIN_HEIGHT - int(20 * const.WIN_SCALE)), use_hud_font=False)
            self.level_text(f'Entidades: {len(self.entity_list)}', const.C_WHITE, (int(10 * const.WIN_SCALE), const.WIN_HEIGHT - int(40 * const.WIN_SCALE)), use_hud_font=False)
            pygame.display.flip()
            EntityMediator.verify_collision(entity_list=self.entity_list)
            EntityMediator.verify_health(entity_list=self.entity_list)
            
            # Checks if the Boss is dead
            if self.name == 'Level7':
                boss_exists = False
                for ent in self.entity_list:
                    if ent.name == 'Enemy8':
                        boss_exists = True
                        break
                if not boss_exists:
                    return True
            
    def pause(self):
        """
        Displays the pause menu, allowing the player to resume or return to the main menu.
        
        :return: True if the player chooses to return to the main menu, False to resume.
        """
        pygame.mixer.music.pause()
        pause_font = pygame.font.SysFont(name="Lucida Sans Unicode", size=const.FONT_SIZE_PAUSE)
        text_surf = pause_font.render('PAUSED', True, const.C_YELLOW).convert_alpha()
        text_rect = text_surf.get_rect(center=(const.WIN_WIDTH // 2, const.WIN_HEIGHT // 2))
        self.window.blit(text_surf, text_rect)

        back_font = pygame.font.SysFont(name="Lucida Sans Unicode", size=const.FONT_SIZE_PAUSE_BACK)
        back_surf = back_font.render(f'PRESS {pygame.key.name(const.GAME_KEY_MENU).upper()} TO RETURN TO MENU', True, const.C_WHITE).convert_alpha()
        back_rect = back_surf.get_rect(center=(const.WIN_WIDTH // 2, (const.WIN_HEIGHT // 2) + int(80 * const.WIN_SCALE)))

        # Add semi-transparent background with border for return-to-menu text
        padding_x = int(15 * const.WIN_SCALE) # Padding horizontal
        padding_y = int(10 * const.WIN_SCALE) # Padding vertical
        border_thickness = int(2 * const.WIN_SCALE) # Border

        # Creates a background rectangle, expanding back_rect with padding
        bg_rect = pygame.Rect(
            back_rect.left - padding_x,
            back_rect.top - padding_y,
            back_rect.width + (2 * padding_x),
            back_rect.height + (2 * padding_y)
        )

       # Creates a temporary surface to allow real transparency (alpha) on the background
        bg_surf = pygame.Surface((bg_rect.width, bg_rect.height), pygame.SRCALPHA)
        pygame.draw.rect(bg_surf, (0, 0, 0, 150), (0, 0, bg_rect.width, bg_rect.height))
        pygame.draw.rect(bg_surf, const.C_WHITE, (0, 0, bg_rect.width, bg_rect.height), border_thickness)
        
        self.window.blit(bg_surf, bg_rect) 
        self.window.blit(back_surf, back_rect) 

        pygame.display.flip()

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == const.GAME_KEY_MENU:
                        return True
                    if event.key == const.GAME_KEY_PAUSE or event.key == pygame.K_ESCAPE:
                        pygame.mixer.music.unpause()
                        return False
            pygame.time.delay(100)
    
    def level_text(self, text: str, text_color: tuple, text_pos: tuple, use_hud_font: bool = False, center=False, right=False):
        """
        Renders and displays text on the level screen (HUD).
        
        :param text: The string content of the text.
        :param text_color: The RGB color tuple of the text.
        :param text_pos: A tuple (x, y) for the text position.
        :param use_hud_font: If True, uses the larger HUD font (Health/Score), else the smaller FPS font.
        :param center: If True, centers the text horizontally at text_pos[0].
        :param right: If True, right-aligns the text at text_pos[0].
        """
        font_to_use = self.font_hud if use_hud_font else self.font
        text_surf: Surface = font_to_use.render(text, True, text_color).convert_alpha()
        if center:
            text_rect: Rect = text_surf.get_rect(centerx=text_pos[0], top=text_pos[1])
        elif right:
            text_rect: Rect = text_surf.get_rect(right=text_pos[0], top=text_pos[1])
        else:
            text_rect: Rect = text_surf.get_rect(left=text_pos[0], top=text_pos[1])
        self.window.blit(source=text_surf, dest=text_rect)
