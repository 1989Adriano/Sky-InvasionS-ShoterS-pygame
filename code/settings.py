import code.const as const
import pygame

from code.const import C_YELLOW, C_BLACK, C_WHITE, WIN_HEIGHT, WIN_WIDTH, PLAYER_KEY_UP, PLAYER_KEY_DOWN, PLAYER_KEY_LEFT, PLAYER_KEY_RIGHT, PLAYER_KEY_SHOT


class Settings:
    def __init__(self, window):
        self.window = window
        img_original = pygame.image.load("asset/menu.jpg").convert_alpha()
        self.surf = pygame.transform.scale(img_original, (WIN_WIDTH, WIN_HEIGHT))
        self.rect = self.surf.get_rect(left=0, top=0)
        self.font_title = pygame.font.SysFont("Lucida Sans Unicode", 100)
        self.font_options = pygame.font.SysFont("Lucida Sans Unicode", 30)

    def run(self):
        options = [
            "P1 UP", "P1 DOWN", "P1 LEFT", "P1 RIGHT", "P1 SHOT",
            "P2 UP", "P2 DOWN", "P2 LEFT", "P2 RIGHT", "P2 SHOT",
            "PAUSE", "MENU", "VOLUME", "BACK"
        ]
        selected_index = 0
        waiting_for_key = False

        while True:
            self.window.blit(self.surf, self.rect)
            self.draw_text("SETTINGS", self.font_title, C_BLACK, (WIN_WIDTH // 2, 80))

            # Column Headers
            self.draw_text("PLAYER 1", self.font_options, C_BLACK, (WIN_WIDTH // 4, 180))
            self.draw_text("PLAYER 2", self.font_options, C_BLACK, (3 * WIN_WIDTH // 4, 180))

            for i, opt in enumerate(options):
                color = C_YELLOW if i == selected_index else C_BLACK
                text = opt
                
                if opt == "VOLUME":
                    text += f": {int(const.SOUND_VOLUME * 100)}%"
                elif opt == "PAUSE":
                    text += f": {pygame.key.name(const.GAME_KEY_PAUSE).upper()}"
                elif opt == "MENU":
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
                    pos = (WIN_WIDTH // 4, 240 + i * 45)
                elif i < 10:  # Player 2 (Right)
                    pos = (3 * WIN_WIDTH // 4, 240 + (i - 5) * 45)
                elif opt == "PAUSE":
                    pos = (WIN_WIDTH // 2, 480)
                elif opt == "MENU":
                    pos = (WIN_WIDTH // 2, 530)
                elif opt == "VOLUME":  # Centered below
                    pos = (WIN_WIDTH // 2, 580)
                else:  # BACK centered at the end
                    pos = (WIN_WIDTH // 2, 630)

                self.draw_text(text, self.font_options, color, pos)

            # Usage instruction centered below the BACK button
            self.draw_text("PRESS ENTER TO SELECT AND ENTER TO CONFIRM", self.font_options, C_WHITE, (WIN_WIDTH // 2, 660))

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                
                if waiting_for_key:
                    if event.type == pygame.KEYDOWN:
                        new_key = event.key
                        opt = options[selected_index]
                        if opt == "PAUSE":
                            const.GAME_KEY_PAUSE = new_key
                        elif opt == "MENU":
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
                        selected_index = (selected_index + 1) % len(options)
                    elif event.key == pygame.K_UP:
                        selected_index = (selected_index - 1) % len(options)
                    elif event.key == pygame.K_LEFT and options[selected_index] == "VOLUME":
                        const.SOUND_VOLUME = max(0.0, const.SOUND_VOLUME - 0.1)
                        pygame.mixer.music.set_volume(const.SOUND_VOLUME)
                    elif event.key == pygame.K_RIGHT and options[selected_index] == "VOLUME":
                        const.SOUND_VOLUME = min(1.0, const.SOUND_VOLUME + 0.1)
                        pygame.mixer.music.set_volume(const.SOUND_VOLUME)
                    elif event.key == pygame.K_RETURN:
                        if options[selected_index] == "BACK":
                            return
                        elif options[selected_index] != "VOLUME":
                            waiting_for_key = True

    def draw_text(self, text, font, color, pos):
        surf = font.render(text, True, color).convert_alpha()
        rect = surf.get_rect(center=pos)
        self.window.blit(surf, rect)
        