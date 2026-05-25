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
                level = Level(self.window, 'Level1', menu_return, player_score)
                level_return = level.run(player_score)
                if level_return:
                    level = Level(self.window, 'Level2', menu_return, player_score)
                    level_return = level.run(player_score)
                    if level_return:
                        level = Level(self.window, 'Level3', menu_return, player_score)
                        level_return = level.run(player_score)
                        if level_return:
                            level = Level(self.window, 'Level4', menu_return, player_score)
                            level_return = level.run(player_score)
                            if level_return:
                                level = Level(self.window, 'Level5', menu_return, player_score)
                                level_return = level.run(player_score)
                                if level_return:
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
