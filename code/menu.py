#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame.image
import pygame.transform
import sys
from code.const import WIN_WIDTH, WIN_HEIGHT, C_BLACK, MENU_OPTION, C_WHITE, C_YELLOW
from pygame import Surface, Rect
from pygame.font import Font



class Menu:
    def __init__(self, window):
        self.window = window
        img_original = pygame.image.load("asset/menu.jpg").convert_alpha()   
        size_window = self.window.get_width()        
        self.surf = pygame.transform.scale(img_original, (size_window, WIN_HEIGHT))   
        self.rect = self.surf.get_rect(left=0, top=0)

    def run(self):       
        # Select start player initial
        menu_option = 0
        # Starting Menu Sound
        pygame.mixer.music.load("asset/menu.wav")
        pygame.mixer.music.play(-1)
    
        while True:
            # Keep Drawing IMG
            self.window.blit(source=self.surf, dest=self.rect)

            # Title config
            self.menu_text(text_size=180, text="Sky InvasionS", text_color=(C_BLACK), text_center_pos=(WIN_WIDTH // 2, 100))
            self.menu_text(text_size=100, text="ShoterS", text_color=(C_BLACK), text_center_pos=(WIN_WIDTH // 2, 190))

            # Menu config
            for i in range(len(MENU_OPTION)):   
                if i == menu_option:         
                    self.menu_text(text_size=25, text=MENU_OPTION[i], text_color=(C_YELLOW), text_center_pos=(WIN_WIDTH // 2, 490 + (i * 30)))
                else:
                    self.menu_text(text_size=25, text=MENU_OPTION[i], text_color=(C_WHITE), text_center_pos=(WIN_WIDTH // 2, 490 + (i * 30)))
            pygame.display.flip()       

            # Check for all events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:                
                    pygame.quit() # close window
                    sys.exit() # end pygame
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN: # Down Key
                        if menu_option < len(MENU_OPTION) - 1:                           
                            menu_option += 1
                        else:
                            menu_option = 0

                    if event.key == pygame.K_UP: # Up Key
                        if menu_option > 0:                           
                            menu_option -= 1
                        else:
                            menu_option = len(MENU_OPTION) - 1

                    if event.key == pygame.K_RETURN: # Enter
                        return MENU_OPTION[menu_option]
                               

    def menu_text(self, text_size: int, text: str, text_color: tuple, text_center_pos: tuple):
        text_font: Font = pygame.font.SysFont("Lucida Sans Unicode", text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(center=text_center_pos)
        self.window.blit(source=text_surf, dest=text_rect)                                        
  