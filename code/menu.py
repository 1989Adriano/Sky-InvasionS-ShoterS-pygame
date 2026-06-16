#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame.image
import pygame.transform
import sys
import code.const as const
from pygame import Surface, Rect
from pygame.font import Font
from code.const import MENU_OPTION, FONT_SIZE_HUD_TEXT



class Menu:
    def __init__(self, window):
        """
        Initializes the Menu class.
        
        :param window: The Pygame surface where the menu will be drawn.
        """
        self.window = window
        self._refresh_ui()

    def _refresh_ui(self):
        """
        Reloads and resizes UI elements (like background image and fonts)
        based on current constants, especially after resolution changes.
        """
        # Reload and resize background image based on current constants
        img_original = pygame.image.load("assets/menu.jpg").convert_alpha()
        self.surf = pygame.transform.scale(img_original, (const.WIN_WIDTH, const.WIN_HEIGHT))
        self.rect = self.surf.get_rect(left=0, top=0)       
        self.font_hud_arrows = pygame.font.SysFont("segoeuisymbol,arialunicodems,lucidasansunicode", int(15 if const.WIN_SCALE == 1.0 else 12), bold=True)

    def run(self):       
        """
        Runs the main menu loop, handling user input for navigation and selection.
        
        :return: The selected menu option as a string.
        """
        # Ensure menu uses correct screen size in case resolution changed in settings
        self._refresh_ui()
        
        # Select start player initial
        menu_option = 0
        # Starting Menu Sound
        pygame.mixer.music.load("assets/menu.wav")
        pygame.mixer.music.play(-1)
    
        while True:
            # Keep Drawing IMG
            self.window.blit(source=self.surf, dest=self.rect)

            # Title config
            self.menu_text(text_size=const.FONT_SIZE_TITLE_MAIN, text="Sky InvasionS", text_color=const.C_BLACK, text_center_pos=(const.WIN_WIDTH // 2, int(100 * const.WIN_SCALE)))
            self.menu_text(text_size=const.FONT_SIZE_TITLE_SUB, text="ShoterS", text_color=const.C_BLACK, text_center_pos=(const.WIN_WIDTH // 2, int(190 * const.WIN_SCALE)))
            
            # Arrows config
            self._render_specific_text(font=self.font_hud_arrows, text="USE ↑ AND ↓ TO NAVIGATE THE MENU AND ENTER TO CONFIRM",\
                                       text_color=const.C_WHITE, text_center_pos=(const.WIN_WIDTH // 2, const.WIN_HEIGHT - int(20 * const.WIN_SCALE)))

            # Menu Background Config
            menu_font = pygame.font.SysFont("Lucida Sans Unicode", const.FONT_SIZE_MENU)
            max_w = max([menu_font.size(opt)[0] for opt in const.MENU_OPTION])
            
            # Padding backgorund
            padding_x = int(10 * const.WIN_SCALE)
            padding_y = int(5 * const.WIN_SCALE)
            
            # Vertical position calculations for the panel
            first_y = int(490 * const.WIN_SCALE)
            last_y = int((490 + (len(const.MENU_OPTION) - 1) * 30) * const.WIN_SCALE)
            
            bg_width = max_w + 2 * padding_x
            bg_height = (last_y - first_y) + const.FONT_SIZE_MENU + 2 * padding_y
            
            bg_rect = pygame.Rect(0, 0, bg_width, bg_height)
            bg_rect.center = (const.WIN_WIDTH // 2, (first_y + last_y) // 2)

            # Draw panel
            bg_surf = pygame.Surface((bg_rect.width, bg_rect.height), pygame.SRCALPHA)
            pygame.draw.rect(bg_surf, (0, 0, 0, 150), (0, 0, bg_rect.width, bg_rect.height), border_radius=int(8 * const.WIN_SCALE)) # Fundo preto com transparência e bordas arredondadas
            pygame.draw.rect(bg_surf, const.C_WHITE, (0, 0, bg_rect.width, bg_rect.height), int(2 * const.WIN_SCALE), border_radius=int(8 * const.WIN_SCALE)) # Borda branca e arredondada
            self.window.blit(bg_surf, bg_rect)

            # Render text over the backgrounds
            for i in range(len(const.MENU_OPTION)):
                text_color = const.C_WHITE
                text_center_pos = (const.WIN_WIDTH // 2, int((490 + (i * 30)) * const.WIN_SCALE))
                if i == menu_option:
                    text_color = const.C_YELLOW
                self.menu_text(text_size=const.FONT_SIZE_MENU, text=const.MENU_OPTION[i], text_color=text_color, text_center_pos=text_center_pos)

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
        """
        Renders and displays text on the menu screen.
        
        :param text_size: The font size of the text.
        :param text: The string content of the text.
        :param text_color: The RGB color tuple of the text.
        :param text_center_pos: A tuple (x, y) representing the center position of the text.
        """
        text_font: Font = pygame.font.SysFont("Lucida Sans Unicode", text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(center=text_center_pos)
        self.window.blit(source=text_surf, dest=text_rect)

    def _render_specific_text(self, font: Font, text: str, text_color: tuple, text_center_pos: tuple):
        """
        Helper method to render text using a pre-loaded font object.
        
        :param font: The Pygame Font object to use.
        :param text: The string content of the text.
        :param text_color: The RGB color tuple of the text.
        :param text_center_pos: A tuple (x, y) representing the center position of the text.
        """
        text_surf: Surface = font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(center=text_center_pos)
        self.window.blit(source=text_surf, dest=text_rect)
  