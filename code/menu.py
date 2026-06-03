#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame.image
import pygame.transform
import sys
import code.const as const
from pygame import Surface, Rect
from pygame.font import Font
from code.const import MENU_OPTION



class Menu:
    def __init__(self, window):
        self.window = window
        self._refresh_ui()

    def _refresh_ui(self):
        # Reload and resize background image based on current constants
        img_original = pygame.image.load("asset/menu.jpg").convert_alpha()
        self.surf = pygame.transform.scale(img_original, (const.WIN_WIDTH, const.WIN_HEIGHT))
        self.rect = self.surf.get_rect(left=0, top=0)

    def run(self):       
        # Ensure menu uses correct screen size in case resolution changed in settings
        self._refresh_ui()
        
        # Select start player initial
        menu_option = 0
        # Starting Menu Sound
        pygame.mixer.music.load("asset/menu.wav")
        pygame.mixer.music.play(-1)
    
        while True:
            # Keep Drawing IMG
            self.window.blit(source=self.surf, dest=self.rect)

            # Title config
            self.menu_text(text_size=const.FONT_SIZE_TITLE_MAIN, text="Sky InvasionS", text_color=const.C_BLACK, text_center_pos=(const.WIN_WIDTH // 2, int(100 * const.WIN_SCALE)))
            self.menu_text(text_size=const.FONT_SIZE_TITLE_SUB, text="ShoterS", text_color=const.C_BLACK, text_center_pos=(const.WIN_WIDTH // 2, int(190 * const.WIN_SCALE)))

            # Menu config
            for i in range(len(const.MENU_OPTION)):   
                if i == menu_option:         
                    self.menu_text(text_size=const.FONT_SIZE_MENU, text=const.MENU_OPTION[i], text_color=const.C_YELLOW, text_center_pos=(const.WIN_WIDTH // 2, int((490 + (i * 30)) * const.WIN_SCALE)))
                else:
                    self.menu_text(text_size=const.FONT_SIZE_MENU, text=const.MENU_OPTION[i], text_color=const.C_WHITE, text_center_pos=(const.WIN_WIDTH // 2, int((490 + (i * 30)) * const.WIN_SCALE)))
            pygame.display.flip()       

            # Check for all events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:                
                    pygame.quit() # close window
                    sys.exit() # end pygame
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN: # Down Key
                        if menu_option < len(const.MENU_OPTION) - 1:                           
                            menu_option += 1
                        else:
                            menu_option = 0

                    if event.key == pygame.K_UP: # Up Key
                        if menu_option > 0:                           
                            menu_option -= 1
                        else:
                            menu_option = len(const.MENU_OPTION) - 1

                    if event.key == pygame.K_RETURN: # Enter
                        return const.MENU_OPTION[menu_option]
                               

    def menu_text(self, text_size: int, text: str, text_color: tuple, text_center_pos: tuple):
        text_font: Font = pygame.font.SysFont("Lucida Sans Unicode", text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(center=text_center_pos)
        self.window.blit(source=text_surf, dest=text_rect)                                        
  