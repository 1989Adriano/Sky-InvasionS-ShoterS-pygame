import pygame
import code.const as const

from code.const import C_YELLOW, C_BLACK, C_WHITE, WIN_HEIGHT, WIN_WIDTH, PLAYER_KEY_UP, PLAYER_KEY_DOWN, PLAYER_KEY_LEFT, PLAYER_KEY_RIGHT, PLAYER_KEY_SHOT


class Settings:
    def __init__(self, window):
        self.window = window
        img_original = pygame.image.load("asset/menu.jpg").convert_alpha()
        self.surf = pygame.transform.scale(img_original, (WIN_WIDTH, WIN_HEIGHT))
        self.rect = self.surf.get_rect(left=0, top=0)
        self.font_title = pygame.font.SysFont("Lucida Sans Unicode", 100)
        self.font_options = pygame.font.SysFont("Lucida Sans Unicode", 25)
        self.font_header = pygame.font.SysFont("Lucida Sans Unicode", 45)
        self.font_back = pygame.font.SysFont("Lucida Sans Unicode", 55)

    def run(self):
        options = [
            "P1 UP", "P1 DOWN", "P1 LEFT", "P1 RIGHT", "P1 SHOT",
            "P2 UP", "P2 DOWN", "P2 LEFT", "P2 RIGHT", "P2 SHOT",
            "BUTTON PAUSE", "BUTTON VOLTAR MENU", "BUTTON VOLUME", "BACK"
        ]
        selected_index = 0
        waiting_for_key = False

        while True:
            self.window.blit(self.surf, self.rect)
            self.draw_text("SETTINGS", self.font_title, C_BLACK, (WIN_WIDTH // 2, 80))

            # Column Headers
            self.draw_text("CONTROLE PLAYER 1", self.font_header, C_BLACK, (WIN_WIDTH // 6, 210))
            self.draw_text("CONTROLE PLAYER 2", self.font_header, C_BLACK, (WIN_WIDTH // 2, 210))
            self.draw_text("BUTTONS", self.font_header, C_BLACK, (5 * WIN_WIDTH // 6, 210))

            for i, opt in enumerate(options):
                color = C_YELLOW if i == selected_index else C_BLACK
                text = opt
                
                if opt == "BUTTON VOLUME":
                    text += f": {int(const.SOUND_VOLUME * 100)}%"
                elif opt == "BUTTON PAUSE":
                    text += f": {pygame.key.name(const.GAME_KEY_PAUSE).upper()}"
                elif opt == "BUTTON VOLTAR MENU":
                    text += f": {pygame.key.name(const.GAME_KEY_MENU).upper()}"
                elif opt == "BACK":
                    pass
                else:
                    p = "Player1" if "P1" in opt else "Player2"
                    if "UP" in opt: key = PLAYER_KEY_UP[p]
                    elif "DOWN" in opt: key = PLAYER_KEY_DOWN[p]
                    elif "LEFT" in opt: key = PLAYER_KEY_LEFT[p]
                    elif "RIGHT" in opt: key = PLAYER_KEY_RIGHT[p]
                    elif "SHOT" in opt: key = PLAYER_KEY_SHOT[p]
                    text += f": {pygame.key.name(key).upper()}"

                if waiting_for_key and i == selected_index:
                    text = "PRESS ANY KEY..."
                    color = (255, 0, 0)

                # Column positioning logic
                if i < 5:  # Player 1 (Left)
                    pos = (WIN_WIDTH // 6, 270 + i * 45)
                elif i < 10:  # Player 2 (Right)
                    pos = (WIN_WIDTH // 2, 270 + (i - 5) * 45)
                elif i < 13:  # Common Buttons (Right Column)
                    pos = (5 * WIN_WIDTH // 6, 270 + (i - 10) * 45)
                else:  # BACK centered at the end
                    pos = (WIN_WIDTH // 2, 560)

                current_font = self.font_back if opt == "BACK" else self.font_options
                self.draw_text(text, current_font, color, pos)

            # Usage instruction centered below the BACK button
            self.draw_text("PRESS ENTER TO SELECT AND ENTER TO CONFIRM", self.font_options, C_WHITE, (WIN_WIDTH // 2, WIN_HEIGHT - 30))

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                
                if waiting_for_key:
                    if event.type == pygame.KEYDOWN:
                        new_key = event.key
                        opt = options[selected_index]
                        if opt == "BUTTON PAUSE":
                            const.GAME_KEY_PAUSE = new_key
                        elif opt == "BUTTON VOLTAR MENU":
                            const.GAME_KEY_MENU = new_key
                        else:
                            p = "Player1" if "P1" in opt else "Player2"
                        if "UP" in opt: PLAYER_KEY_UP[p] = new_key
                        elif "DOWN" in opt: PLAYER_KEY_DOWN[p] = new_key
                        elif "LEFT" in opt: PLAYER_KEY_LEFT[p] = new_key
                        elif "RIGHT" in opt: PLAYER_KEY_RIGHT[p] = new_key
                        elif "SHOT" in opt: PLAYER_KEY_SHOT[p] = new_key
                        waiting_for_key = False
                    continue

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN:
                        if selected_index in [4, 9, 12]:  # End of P1, P2, and Buttons columns
                            selected_index = 13  # Jump directly to BACK
                        elif selected_index == 13:
                            selected_index = 0  # Return to top (P1 UP)
                        else:
                            selected_index += 1
                    elif event.key == pygame.K_UP:
                        if selected_index in [0, 5, 10]:  # Top of P1, P2, and Buttons columns
                            selected_index = 13  # Jump to BACK (circularity)
                        elif selected_index == 13:
                            selected_index = 12  # Return to the end of the last column (Volume)
                        else:
                            selected_index -= 1
                    elif event.key == pygame.K_LEFT:
                        if options[selected_index] == "BUTTON VOLUME":
                            const.SOUND_VOLUME = max(0.0, const.SOUND_VOLUME - 0.1)
                            pygame.mixer.music.set_volume(const.SOUND_VOLUME)
                        elif selected_index < 13:  # Column navigation (P1 -> Buttons -> P2 -> P1)
                            if selected_index < 5: selected_index = min(selected_index + 10, 12)
                            elif selected_index < 10: selected_index -= 5
                            else: selected_index -= 5
                    elif event.key == pygame.K_RIGHT:
                        if options[selected_index] == "BUTTON VOLUME":
                            const.SOUND_VOLUME = min(1.0, const.SOUND_VOLUME + 0.1)
                            pygame.mixer.music.set_volume(const.SOUND_VOLUME)
                        elif selected_index < 13:  # Column navigation (P1 -> P2 -> Buttons -> P1)
                            if selected_index < 5: selected_index += 5
                            elif selected_index < 10: selected_index = min(selected_index + 5, 12)
                            else: selected_index -= 10
                    elif event.key == pygame.K_RETURN:
                        if options[selected_index] == "BACK":
                            return
                        elif options[selected_index] != "BUTTON VOLUME":
                            waiting_for_key = True

    def draw_text(self, text, font, color, pos):
        surf = font.render(text, True, color).convert_alpha()
        rect = surf.get_rect(center=pos)
        self.window.blit(surf, rect)
        