import os
import pygame
import code.const as const


class Settings:
    def __init__(self, window):
        """
        Initializes the Settings menu.
        
        :param window: The Pygame surface where the settings will be drawn.
        """
        self.window = window
        self._refresh_ui()

    def _refresh_ui(self):
        """
        Reloads fonts and background assets based on the current window resolution.
        This ensures UI elements are correctly scaled after resolution changes.
        """
        # Reload assets based on current size defined in const
        img_original = pygame.image.load("assets/menu.jpg").convert_alpha()
        self.surf = pygame.transform.scale(img_original, (const.WIN_WIDTH, const.WIN_HEIGHT))
        self.rect = self.surf.get_rect(left=0, top=0)
        self.font_title = pygame.font.SysFont("Lucida Sans Unicode", const.FONT_SIZE_SETTINGS_TITLE)
        self.font_options = pygame.font.SysFont("Lucida Sans Unicode", const.FONT_SIZE_MENU)
        self.font_header = pygame.font.SysFont("Lucida Sans Unicode", const.FONT_SIZE_HEADER)
        self.font_back = pygame.font.SysFont("Lucida Sans Unicode", const.FONT_SIZE_BACK)

    def run(self):
        """
        Runs the settings menu loop, handling user input for various game configurations
        like key bindings, volume, and resolution.
        """
        options = [
            "P1 UP", "P1 DOWN", "P1 LEFT", "P1 RIGHT", "P1 SHOT",
            "P2 UP", "P2 DOWN", "P2 LEFT", "P2 RIGHT", "P2 SHOT",
            "BUTTON PAUSE", "BUTTON BACK MENU", "MASTER VOLUME", "GAME VOLUME",
            "RESOLUTION", "BACK"
        ]
        selected_index = 0
        waiting_for_key = False

        while True:
            self.window.blit(self.surf, self.rect)
            self.draw_text("SETTINGS", self.font_title, const.C_BLACK, (const.WIN_WIDTH // 2, int(80 * const.WIN_SCALE))) # Title

            # Column Headers
            self.draw_text("CONTROLE PLAYER 1", self.font_header, const.C_BLACK, (const.WIN_WIDTH // 6, int(210 * const.WIN_SCALE))) # P1 Header
            self.draw_text("CONTROLE PLAYER 2", self.font_header, const.C_BLACK, (const.WIN_WIDTH // 2, int(210 * const.WIN_SCALE))) # P2 Header
            self.draw_text("BUTTONS", self.font_header, const.C_BLACK, (5 * const.WIN_WIDTH // 6, int(210 * const.WIN_SCALE))) # Buttons Header

            options_data = []
            for i, opt in enumerate(options):               
                color = const.C_YELLOW if i == selected_index else (const.C_WHITE if i < 15 else const.C_BLACK)
                text = opt
                
                if opt == "MASTER VOLUME":
                    text += f": {int(const.MUSIC_VOLUME * 100)}%"
                elif opt == "GAME VOLUME":
                    text += f": {int(const.SFX_VOLUME * 100)}%"
                elif opt == "BUTTON PAUSE":
                    text += f": {pygame.key.name(const.GAME_KEY_PAUSE).upper()}"
                elif opt == "BUTTON BACK MENU":
                    text += f": {pygame.key.name(const.GAME_KEY_MENU).upper()}"
                elif opt == "RESOLUTION":
                    if waiting_for_key and i == selected_index:
                        # Shows the target resolution (preview) while editing
                        next_scale = 0.5 if const.WIN_SCALE == 1.0 else 1.0
                        text += f": {int(1400 * next_scale)}x{int(700 * next_scale)}"
                    else:
                        text += f": {const.WIN_WIDTH}x{const.WIN_HEIGHT}"
                elif opt == "BACK":
                    pass
                else:
                    p = "Player1" if "P1" in opt else "Player2"
                    if "UP" in opt: key = const.PLAYER_KEY_UP[p]
                    elif "DOWN" in opt: key = const.PLAYER_KEY_DOWN[p]
                    elif "LEFT" in opt: key = const.PLAYER_KEY_LEFT[p]
                    elif "RIGHT" in opt: key = const.PLAYER_KEY_RIGHT[p]
                    elif "SHOT" in opt: key = const.PLAYER_KEY_SHOT[p]
                    text += f": {pygame.key.name(key).upper()}"

                if waiting_for_key and i == selected_index:
                    color = (255, 0, 0)
                    if "VOLUME" in opt or opt == "RESOLUTION":
                        # Keeps the value visible and adds decorative arrows around it
                        parts = text.split(": ")
                        text = f"{parts[0]}: < {parts[1]} >"
                    else:
                        text = "PRESS ANY KEY..."

                # Y spacing increased to 70 to accommodate larger fonts without overlapping
                if i < 5:  # Player 1 (Left)
                    pos = (const.WIN_WIDTH // 6, int((270 + i * 70) * const.WIN_SCALE))
                elif i < 10:  # Player 2 (Right)
                    pos = (const.WIN_WIDTH // 2, int((270 + (i - 5) * 70) * const.WIN_SCALE))
                elif i < 15:  # Common Buttons (Right Column)
                    pos = (5 * const.WIN_WIDTH // 6, int((270 + (i - 10) * 70) * const.WIN_SCALE))
                else:  # BACK centered at the end
                    pos = (const.WIN_WIDTH // 2, int(620 * const.WIN_SCALE))

                options_data.append({'text': text, 'color': color, 'pos': pos, 'opt': opt})

            # Draw backgrounds for the 3 columns (P1, P2, and Buttons)
            groups = [
                (range(0, 5), const.WIN_WIDTH // 6),      # P1
                (range(5, 10), const.WIN_WIDTH // 2),     # P2
                (range(10, 15), 5 * const.WIN_WIDTH // 6) # Buttons
            ]

            padding_x = int(15 * const.WIN_SCALE)
            padding_y = int(10 * const.WIN_SCALE)

            for indices, center_x in groups:
                # Calculate width based on the current longest text in the column
                max_w = max([self.font_options.size(options_data[i]['text'])[0] for i in indices])
                
                # Initial and final Y based on 70px spacing
                first_y = int(270 * const.WIN_SCALE)
                last_y = int(550 * const.WIN_SCALE)
                
                bg_w = max_w + 2 * padding_x
                bg_h = (last_y - first_y) + int(const.FONT_SIZE_MENU * const.WIN_SCALE) + 2 * padding_y
                
                bg_rect = pygame.Rect(0, 0, bg_w, bg_h)
                bg_rect.center = (center_x, (first_y + last_y + int(const.FONT_SIZE_MENU * 0.5 * const.WIN_SCALE)) // 2)

                # Draw the panel
                bg_surf = pygame.Surface((bg_rect.width, bg_rect.height), pygame.SRCALPHA)
                pygame.draw.rect(bg_surf, (0, 0, 0, 150), (0, 0, bg_rect.width, bg_rect.height), border_radius=int(8 * const.WIN_SCALE))
                pygame.draw.rect(bg_surf, const.C_WHITE, (0, 0, bg_rect.width, bg_rect.height), int(2 * const.WIN_SCALE), border_radius=int(8 * const.WIN_SCALE))
                self.window.blit(bg_surf, bg_rect)

            # Render text over the backgrounds
            for i, data in enumerate(options_data):
                current_font = self.font_back if data['opt'] == "BACK" else self.font_options
                self.draw_text(data['text'], current_font, data['color'], data['pos'])

            # Dynamic instruction in the screen footer
            instruction = "PRESS ENTER TO SELECT"
            if waiting_for_key:
                curr_opt = options[selected_index]
                if "VOLUME" in curr_opt:
                    instruction = "USE  < >  ARROWS TO ADJUST - ENTER TO CONFIRM"
                elif curr_opt == "RESOLUTION":
                    instruction = "PRESS ENTER TO CHANGE RESOLUTION"
                else:
                    instruction = "PRESS THE DESIRED KEY TO REMAP"            
           
            self.draw_text(instruction, self.font_options, const.C_WHITE, (const.WIN_WIDTH // 2, const.WIN_HEIGHT - int(30 * const.WIN_SCALE)))

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                
                if waiting_for_key:
                    if event.type == pygame.KEYDOWN:
                        new_key = event.key
                        opt = options[selected_index]
                        
                        if opt == "MASTER VOLUME":
                            if event.key == pygame.K_LEFT:
                                const.MUSIC_VOLUME = max(0.0, const.MUSIC_VOLUME - 0.1)
                                pygame.mixer.music.set_volume(const.MUSIC_VOLUME)
                            elif event.key == pygame.K_RIGHT:
                                const.MUSIC_VOLUME = min(1.0, const.MUSIC_VOLUME + 0.1)
                                pygame.mixer.music.set_volume(const.MUSIC_VOLUME)
                            elif event.key in [pygame.K_RETURN, pygame.K_ESCAPE]:
                                waiting_for_key = False
                        elif opt == "GAME VOLUME":
                            if event.key == pygame.K_LEFT:
                                const.SFX_VOLUME = max(0.0, const.SFX_VOLUME - 0.1)
                            elif event.key == pygame.K_RIGHT:
                                const.SFX_VOLUME = min(1.0, const.SFX_VOLUME + 0.1)
                            elif event.key in [pygame.K_RETURN, pygame.K_ESCAPE]:
                                waiting_for_key = False
                        elif opt == "RESOLUTION":
                            if event.key == pygame.K_RETURN:
                                self._toggle_resolution()
                                waiting_for_key = False
                            elif event.key == pygame.K_ESCAPE:
                                waiting_for_key = False
                        else:
                            if opt == "BUTTON PAUSE":
                                const.GAME_KEY_PAUSE = new_key
                            elif opt == "BUTTON BACK MENU":
                                const.GAME_KEY_MENU = new_key
                            else:
                                p = "Player1" if "P1" in opt else "Player2"
                                if "UP" in opt: const.PLAYER_KEY_UP[p] = new_key
                                elif "DOWN" in opt: const.PLAYER_KEY_DOWN[p] = new_key
                                elif "LEFT" in opt: const.PLAYER_KEY_LEFT[p] = new_key
                                elif "RIGHT" in opt: const.PLAYER_KEY_RIGHT[p] = new_key
                                elif "SHOT" in opt: const.PLAYER_KEY_SHOT[p] = new_key
                            waiting_for_key = False
                    continue

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN:
                        if selected_index in [4, 9, 14]:  # End of columns
                            selected_index = 15  # Jump directly to BACK
                        elif selected_index == 15:
                            selected_index = 0  # Return to top (P1 UP)
                        else:
                            selected_index += 1
                    elif event.key == pygame.K_UP:
                        if selected_index in [0, 5, 10]:  # Top of P1, P2, and Buttons columns
                            selected_index = 15  # Jump to BACK (circularity)
                        elif selected_index == 15:
                            selected_index = 14  # Return to the end of the last column (RESOLUTION)
                        else:
                            selected_index -= 1
                    elif event.key == pygame.K_LEFT:
                        if selected_index < 15:  # Column navigation
                            if selected_index < 5: selected_index = min(selected_index + 10, 14)
                            elif selected_index < 10: selected_index -= 5
                            else: selected_index -= 5
                    elif event.key == pygame.K_RIGHT:
                        if selected_index < 15:  # Column navigation
                            if selected_index < 5: selected_index += 5
                            elif selected_index < 10: selected_index = min(selected_index + 5, 14)
                            else: selected_index -= 10
                    elif event.key == pygame.K_RETURN:
                        if options[selected_index] == "BACK":
                            return
                        else:
                            waiting_for_key = True

    def _toggle_resolution(self):
        """
        Toggles the game's resolution between 1400x700 (scale 1.0) and 700x350 (scale 0.5).
        Updates all relevant constants and reinitializes the display.
        """
        old_scale = const.WIN_SCALE
        # Toggle between 0.5 (700x350) and 1.0 (1400x700)
        const.WIN_SCALE = 0.5 if const.WIN_SCALE == 1.0 else 1.0
        const.WIN_WIDTH = int(1400 * const.WIN_SCALE)
        const.WIN_HEIGHT = int(700 * const.WIN_SCALE)

        # Apply separate variables depending on the selected scale
        if const.WIN_SCALE == 1.0:
            const.FONT_SIZE_TITLE_MAIN = const.F_TITLE_10
            const.FONT_SIZE_TITLE_SUB = const.F_SUB_10
            const.FONT_SIZE_MENU = const.F_MENU_10
            const.FONT_SIZE_SCORE_TITLE = const.F_SCORE_T_10
            const.FONT_SIZE_SCORE = const.F_SCORE_10
            const.FONT_SIZE_HEADER = const.F_HEADER_10
            const.FONT_SIZE_HEALTH = const.F_HEALTH_10
            const.FONT_SIZE_WIN_LOSE = const.F_WIN_10
            const.FONT_SIZE_SETTINGS_TITLE = const.F_SET_T_10
            const.FONT_SIZE_BACK = const.F_BACK_10
            const.FONT_SIZE_STAGE = const.F_STAGE_10
            const.FONT_SIZE_PAUSE = const.F_PAUSE_10
            const.FONT_SIZE_PAUSE_BACK = const.F_PAUSE_B_10
            const.FONT_SIZE_HUD_FPS = const.F_HUD_FPS_10
            const.FONT_SIZE_HUD_TEXT = const.F_HUD_TXT_10
            const.FONT_SIZE_SCORE_MSG = const.F_SCORE_MSG_10
            const.FONT_SIZE_SCORE_INPUT = const.F_SCORE_I_10
            const.HUD_POS_Y = const.HUD_POS_Y_10
            const.HUD_POS_P1 = const.HUD_POS_P1_10
            const.HUD_POS_TIME = const.HUD_POS_TIME_10
            const.HUD_POS_P2 = const.HUD_POS_P2_10
        else:
            const.FONT_SIZE_TITLE_MAIN = const.F_TITLE_05
            const.FONT_SIZE_TITLE_SUB = const.F_SUB_05
            const.FONT_SIZE_MENU = const.F_MENU_05
            const.FONT_SIZE_SCORE_TITLE = const.F_SCORE_T_05
            const.FONT_SIZE_SCORE = const.F_SCORE_05
            const.FONT_SIZE_HEADER = const.F_HEADER_05
            const.FONT_SIZE_HEALTH = const.F_HEALTH_05
            const.FONT_SIZE_WIN_LOSE = const.F_WIN_05
            const.FONT_SIZE_SETTINGS_TITLE = const.F_SET_T_05
            const.FONT_SIZE_BACK = const.F_BACK_05
            const.FONT_SIZE_STAGE = const.F_STAGE_05
            const.FONT_SIZE_PAUSE = const.F_PAUSE_05
            const.FONT_SIZE_PAUSE_BACK = const.F_PAUSE_B_05
            const.FONT_SIZE_HUD_FPS = const.F_HUD_FPS_05
            const.FONT_SIZE_HUD_TEXT = const.F_HUD_TXT_05
            const.FONT_SIZE_SCORE_MSG = const.F_SCORE_MSG_05
            const.FONT_SIZE_SCORE_INPUT = const.F_SCORE_I_05
            const.HUD_POS_Y = const.HUD_POS_Y_05
            const.HUD_POS_P1 = const.HUD_POS_P1_05
            const.HUD_POS_TIME = const.HUD_POS_TIME_05
            const.HUD_POS_P2 = const.HUD_POS_P2_05

        # Manual adjustment of Score positions for each resolution
        if const.WIN_SCALE == 1.0:
            const.SCORE_POS['Title'] = (const.WIN_WIDTH / 2, 140)
            const.SCORE_POS['EnterName'] = (const.WIN_WIDTH / 2, 220)
            const.SCORE_POS['Label'] = (const.WIN_WIDTH / 2, 230)
            const.SCORE_POS['Name'] = (const.WIN_WIDTH / 2, 380)
            for i in range(10):
                const.SCORE_POS[i] = (const.WIN_WIDTH / 2, 280 + (i * 40))
            const.SCORE_POS['Back'] = (const.WIN_WIDTH / 2, const.WIN_HEIGHT - 25)
            const.SCORE_POS['WinLose'] = (const.WIN_WIDTH // 2, const.WIN_HEIGHT // 2)
        else:
            # Values reduced and compressed for 350px height
            const.SCORE_POS['Title'] = (const.WIN_WIDTH / 2, 60)
            const.SCORE_POS['EnterName'] = (const.WIN_WIDTH / 2, 120)
            const.SCORE_POS['Label'] = (const.WIN_WIDTH / 2, 105)
            const.SCORE_POS['Name'] = (const.WIN_WIDTH / 2, 200)
            for i in range(10):
                # Rank positioned lower (from 85 to 115) for better visualization
                const.SCORE_POS[i] = (const.WIN_WIDTH / 2, 125 + (i * 20))
            const.SCORE_POS['Back'] = (const.WIN_WIDTH / 2, const.WIN_HEIGHT - 25)
            const.SCORE_POS['WinLose'] = (const.WIN_WIDTH / 2, const.WIN_HEIGHT / 2)

        # Recalculate entity speeds to avoid being too slow/fast
        for key in const.ENTITY_SPEED:
            const.ENTITY_SPEED[key] = (const.ENTITY_SPEED[key] / old_scale) * const.WIN_SCALE

        # Center window on monitor when resetting display mode
        os.environ['SDL_VIDEO_CENTERED'] = '1'
        
        # Retrieve current flags (like NOFRAME) to keep border configuration
        flags = pygame.display.get_surface().get_flags()
        # Apply change to the window and update local reference
        self.window = pygame.display.set_mode((const.WIN_WIDTH, const.WIN_HEIGHT), flags)
        
        # Update internal menu fonts and images for the new size
        self._refresh_ui()

    def draw_text(self, text, font, color, pos):
        """
        Renders and draws text on the window, centered at the given position.
        This is a helper method for consistent text rendering within the Settings class.
        
        :param text: The string content of the text.
        :param font: The Pygame Font object to use.
        :param color: The RGB color tuple of the text.
        :param pos: A tuple (x, y) representing the center position of the text.
        """
        surf = font.render(text, True, color).convert_alpha()
        rect = surf.get_rect(center=pos)
        self.window.blit(surf, rect)
        