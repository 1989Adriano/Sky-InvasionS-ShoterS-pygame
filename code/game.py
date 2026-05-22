#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame
from code.menu import Menu, MENU_OPTION
from code.const import WIN_WIDTH, WIN_HEIGHT
from code.level import Level


class Game:
    def __init__(self):
        # Start System
        pygame.init()
        # Size Scream/Window
        self.window = pygame.display.set_mode(size=(WIN_WIDTH, WIN_HEIGHT))


    def run(self, ):
        # Looping Menu Window
        while True:
            menu = Menu(self.window)
            menu_return = menu.run()

            # Choice Menu Itens
            if menu_return in [MENU_OPTION[0], MENU_OPTION[1], MENU_OPTION[2]]:
                player_score = [0, 0] # [Player1, Player2]
                level = Level(self.window, 'Level1', menu_return, player_score)
                level_return = level.run(player_score)
                if level_return:
                    level = Level(self.window, 'Level2', menu_return, player_score)
                    level_return = level.run(player_score)
                    
                    if level_return:
                        level = Level(self.window, 'Level3', menu_return, player_score)
                        level_return = level.run(player_score)
                        
                else:
                    pass

            elif menu_return == MENU_OPTION[3]:
                pass            
           
            elif menu_return == MENU_OPTION[4]:
                pygame.quit()
                quit()
            else:
                pass
