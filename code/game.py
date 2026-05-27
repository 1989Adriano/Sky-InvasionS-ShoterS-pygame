#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame
from code.menu import Menu, MENU_OPTION
from code.const import WIN_WIDTH, WIN_HEIGHT, SOUND_VOLUME
from code.level import Level
from code.score import Score
from code.settings import Settings


class Game:
    def __init__(self):
        # Start System
        pygame.init()
        pygame.mixer.music.set_volume(SOUND_VOLUME)
        # Size Scream/Window
        self.window = pygame.display.set_mode(size=(WIN_WIDTH, WIN_HEIGHT))

    def run(self, ):
        # Looping Menu Window
        while True:
            score = Score(self.window)
            menu = Menu(self.window)
            menu_return = menu.run()

            # Choice Menu Itens
            if menu_return in [MENU_OPTION[0], MENU_OPTION[1], MENU_OPTION[2]]:
                player_score = [0, 0] # [Player1, Player2]
                all_levels_completed = False
                
                # List of all levels to play
                levels_to_play = ['Level1', 'Level2', 'Level3', 'Level4', 'Level5', 'Level6', 'Level7']
                
                for level_name in levels_to_play:
                    level = Level(self.window, level_name, menu_return, player_score)
                    level_return = level.run(player_score)
                    if not level_return: # If player loses or returns to menu
                        all_levels_completed = False
                        break # Exit the level progression loop
                else: # This 'else' block executes if the loop completes without a 'break'
                    all_levels_completed = True

                # Call the save in the journey finished(winning or losing)
                score.save(menu_return, player_score, all_levels_completed)

            elif menu_return == MENU_OPTION[3]:
                score.show()           

            elif menu_return == MENU_OPTION[4]:
                settings = Settings(self.window)
                settings.run()

            elif menu_return == MENU_OPTION[5]:
                pygame.quit()
                quit()
            else:
                pass
