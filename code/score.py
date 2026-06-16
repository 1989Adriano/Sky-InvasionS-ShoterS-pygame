import sys
import pygame
import code.const as const
from pygame.font import Font
from pygame import Surface, Rect
from datetime import datetime
from code.db_proxy import DBProxy


class Score:
    """Handles the scoring system, including saving high scores and displaying the Top 10."""

    def __init__(self, window: Surface = None):
        """
        Initializes the Score class.
        :param window: The Pygame surface where the score will be drawn.
        """
        self.window = window
        self._refresh_ui()

    def _refresh_ui(self) -> None:
        """Reloads fonts and background assets based on the current window resolution."""
        img = pygame.image.load("assets/Score.png").convert_alpha()
        self.surf = pygame.transform.scale(img, (const.WIN_WIDTH, const.WIN_HEIGHT))
        self.rect = self.surf.get_rect(left=0, top=0)
        self.font_title = pygame.font.SysFont("Lucida Sans Unicode", const.FONT_SIZE_SCORE_TITLE)
        self.font_status = pygame.font.SysFont("Segoe UI", const.FONT_SIZE_WIN_LOSE)
        self.font_header = pygame.font.SysFont("Consolas", const.FONT_SIZE_HEADER)
        self.font_list = pygame.font.SysFont("Consolas", const.FONT_SIZE_SCORE)       
        self.font_msg = pygame.font.SysFont("Lucida Sans Unicode", int(20 if const.WIN_SCALE == 1.0 else 18), bold=True)
        self.font_input = pygame.font.SysFont("Lucida Sans Unicode", const.FONT_SIZE_SCORE_INPUT)

    def save(self, game_mode: str, player_score: list[int], is_victory: bool) -> None:
        """
        Displays the victory/defeat screen and prompts the player to save their score.
        :param game_mode: The selected game mode (1P, 2P Coop, 2P Comp).
        :param player_score: List containing scores for Player 1 and Player 2.
        :param is_victory: Boolean indicating if the game ended in victory.
        """
        self._refresh_ui()
        pygame.mixer.music.load("assets/score.mp3")
        pygame.mixer.music.play(-1)
        name = ''
        status_text = 'YOU WIN!!' if is_victory else 'YOU LOSE'

        # Show centered status message first
        while True:
            self.window.blit(source=self.surf, dest=self.rect)
            self.draw_text(self.font_status, status_text, const.C_YELLOW, const.SCORE_POS['WinLose'])
            self.draw_text(self.font_msg, 'PRESS ENTER TO CONTINUE', const.C_WHITE, const.SCORE_POS['Back'])
            pygame.display.flip()

            go_next = False
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        go_next = True
            if go_next:
                break
        
        if game_mode == const.MENU_OPTION[0]:
            score = player_score[0]
            text = 'Enter Player 1 NAME (3 Characters):'
        elif game_mode == const.MENU_OPTION[1]:
            score = player_score[0] + player_score[1]
            text = 'Enter Team NAME (3 Characters):'
        elif game_mode == const.MENU_OPTION[2]:
            if player_score[0] >= player_score[1]:
                score = player_score[0]
                text = 'Enter Player 1 NAME (3 Characters):'
            else:
                score = player_score[1]
                text = 'Enter Player 2 NAME (3 Characters):'

        while True:
            self.window.blit(source=self.surf, dest=self.rect)
            self.draw_text(self.font_input, text, const.C_YELLOW, const.SCORE_POS['EnterName'])
            self.draw_text(self.font_title, name, const.C_YELLOW, const.SCORE_POS['Name'])
            self.draw_text(self.font_msg, '3 CHARS AND PRESS ENTER TO SAVE', const.C_WHITE, const.SCORE_POS['Back'])
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:             
                    if event.key == pygame.K_RETURN and len(name) == 3:
                        with DBProxy('DBScore.db') as db_proxy:
                            db_proxy.save({'name': name, 'score': score, 'date': self.get_formatted_date()})
                        return
                    elif event.key == pygame.K_BACKSPACE:
                        name = name[:-1]                    
                    elif len(name) < 3 and event.unicode.isalnum():
                        name += event.unicode.upper()            

    def show(self) -> None:
        """Retrieves and displays the Top 10 high scores from the database."""
        self._refresh_ui()
        pygame.mixer.music.load("assets/score.mp3") 
        pygame.mixer.music.play(-1)        
        with DBProxy('DBScore.db') as db_proxy:
            list_score = db_proxy.retrieve_top10()

        while True:            
            self.window.blit(source=self.surf, dest=self.rect)
            self.draw_text(self.font_title, 'TOP 10 SCORE', const.C_YELLOW, const.SCORE_POS['Title'])
            
            # Restores the original header for 1400 and uses a compact one for 700
            if const.WIN_SCALE == 1.0:
                header_text = "  RANK        NOME        SCORE      DATA"
            else:
                header_text = "RANK    NOME    SCORE    DATA"

            text_width = self.font_header.size(header_text)[0]
            list_x = (const.WIN_WIDTH - text_width) // 2

            # Left-justified header with the new larger font
            self.draw_text(self.font_header, header_text, const.C_YELLOW, (list_x, const.SCORE_POS['Label'][1]), align='left')

            for i in range(len(list_score)):
                # row: [id, name, score, date]
                row = list_score[i]
                if const.WIN_SCALE == 1.0:
                    # Original spacing (12, 12, 10) which was correct at the beginning
                    score_line = f"{' '*4}{i+1:02d}{' '*19}{row[1]:<3}{' '*18}{row[2]:05d}{' '*15}{row[3]}"
                else:
                    # Reduced spacing (4, 4, 4) so the small version doesn't leak off the screen
                    score_line = f"{i+1:02d}{' '*6}{' '*2}{row[1]:<3}{' '*6}{row[2]:05d}{' '*6}{row[3]}"

                self.draw_text(self.font_list, score_line, const.C_YELLOW, (list_x, const.SCORE_POS[i][1]), align='left')

            self.draw_text(self.font_msg, 'PRESS ESC TO RETURN TO MENU', const.C_WHITE, const.SCORE_POS['Back'])

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return
            pygame.display.flip()

    def draw_text(self, font: Font, text: str, text_color: tuple, text_pos: tuple, align: str = 'center') -> None:
        """
        Utility method to render and draw text on the window.
        :param font: Pygame Font object.
        :param text: String to be displayed.
        :param text_color: RGB tuple.
        :param text_pos: X and Y coordinates.
        :param align: Alignment mode ('center', 'left', 'right').
        """
        text_surf: Surface = font.render(text, True, text_color).convert_alpha()
        if align == 'center':
            text_rect: Rect = text_surf.get_rect(center=text_pos)
        elif align == 'left':
            text_rect: Rect = text_surf.get_rect(left=text_pos[0], centery=text_pos[1])
        elif align == 'right':
            text_rect: Rect = text_surf.get_rect(right=text_pos[0], centery=text_pos[1])
        self.window.blit(source=text_surf, dest=text_rect)

    @staticmethod
    def get_formatted_date() -> str:
        """
        Returns the current date formatted as DD/MM/YYYY.
        
        :return: String representation of the current date.
        """
        current_datetime = datetime.now()
        current_date = current_datetime.strftime("%d/%m/%Y")
        return str(current_date)

    