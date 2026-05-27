from datetime import datetime
import sys
import pygame
from pygame.font import Font
from pygame import Surface, Rect
from code.const import C_YELLOW, SCORE_POS, MENU_OPTION, C_WHITE, WIN_WIDTH, WIN_HEIGHT
from code.db_proxy import DBProxy


class Score:
    def __init__(self, window=None):
        self.window = window
        self.surf = pygame.image.load("asset/Score.png").convert_alpha()
        self.rect = self.surf.get_rect(left=0, top=0)
        self.font_50 = pygame.font.SysFont("Lucida Sans Unicode", 90)  # Top 10 score
        self.font_status = pygame.font.SysFont("Segoe UI", 100, bold=True)  # Win/lose
        self.font_header_list = pygame.font.SysFont("Consolas", 45, bold=True)  # Larger header
        self.font_20 = pygame.font.SysFont("Consolas", 25)  # Label list
        self.font_msg = pygame.font.SysFont("Lucida Sans Unicode", 20)

    def save(self, game_mode: str, player_score: list[int], is_victory: bool):
        pygame.mixer.music.load("asset/score.mp3")
        pygame.mixer.music.play(-1)
        db_proxy = DBProxy('DBScore.db')
        name = ''
        status_text = 'YOU WIN!!' if is_victory else 'YOU LOSE'

        # Show centered status message first
        while True:
            self.window.blit(source=self.surf, dest=self.rect)
            self.draw_text(self.font_status, status_text, C_YELLOW, (WIN_WIDTH // 2, WIN_HEIGHT // 2))
            self.draw_text(self.font_msg, 'Press ENTER to continue', C_WHITE, SCORE_POS['Back'])
            pygame.display.flip()

            go_next = False
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        go_next = True
            if go_next:
                break
        
        # Define the final score and the text learning is based on game mode
        if game_mode == MENU_OPTION[0]:
            score = player_score[0]
            text = 'Enter Player 1 name (3 Characters):'
        elif game_mode == MENU_OPTION[1]:
            score = player_score[0] + player_score[1]
            text = 'Enter Team name (3 Characters):'
        elif game_mode == MENU_OPTION[2]:
            if player_score[0] >= player_score[1]:
                score = player_score[0]
                text = 'Enter Player 1 name (3 Characters):'
            else:
                score = player_score[1]
                text = 'Enter Player 2 name (3 Characters):'

        while True:
            self.window.blit(source=self.surf, dest=self.rect)
            self.draw_text(self.font_50, text, C_YELLOW, SCORE_POS['EnterName'])
            self.draw_text(self.font_50, name, C_YELLOW, SCORE_POS['Name'])
            self.draw_text(self.font_msg, 'Type 3 chars and press ENTER to save', C_WHITE, SCORE_POS['Back'])
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                elif event.type == pygame.KEYDOWN:             
                    if event.key == pygame.K_RETURN and len(name) == 3:
                        db_proxy.save({'name': name, 'score': score, 'date': self.get_formatted_date()})
                        db_proxy.close()
                        return
                    elif event.key == pygame.K_BACKSPACE:
                        name = name[:-1]                    
                    elif len(name) < 3 and event.unicode.isalnum():
                        name += event.unicode.upper()            

    def show(self):
        pygame.mixer.music.load("asset/score.mp3") 
        pygame.mixer.music.play(-1)        
        db_proxy = DBProxy('DBScore.db')
        list_score = db_proxy.retrieve_top10()
        db_proxy.close()

        while True:            
            self.window.blit(source=self.surf, dest=self.rect)
            self.draw_text(self.font_50, 'TOP 10 SCORE', C_YELLOW, SCORE_POS['Title'])
            
            # Calculate width using the header font to maintain correct centering
            header_text = "RANK    NOME    SCORE    DATA"
            text_width = self.font_header_list.size(header_text)[0]
            list_x = (WIN_WIDTH - text_width) // 2

            # Left-justified header with the new larger font
            self.draw_text(self.font_header_list, header_text, C_YELLOW, (list_x, SCORE_POS['Label'][1]), align='left')

            for i in range(len(list_score)):
                # row: [id, name, score, date]
                row = list_score[i]
                # Left-justified result line
                score_line = f"{i+1:02d}{' '*12}{row[1]:<3}{' '*12}{row[2]:05d}{' '*10}{row[3]}"

                self.draw_text(self.font_20, score_line, C_YELLOW, (list_x, SCORE_POS[i][1]), align='left')

            self.draw_text(self.font_msg, 'Press ESC to return to Menu', C_WHITE, SCORE_POS['Back'])

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return
            pygame.display.flip()

    def draw_text(self, font: Font, text: str, text_color: tuple, text_pos: tuple, align='center'):
        text_surf: Surface = font.render(text, True, text_color).convert_alpha()
        if align == 'center':
            text_rect: Rect = text_surf.get_rect(center=text_pos)
        elif align == 'left':
            text_rect: Rect = text_surf.get_rect(left=text_pos[0], centery=text_pos[1])
        elif align == 'right':
            text_rect: Rect = text_surf.get_rect(right=text_pos[0], centery=text_pos[1])
        self.window.blit(source=text_surf, dest=text_rect)

    @staticmethod
    def get_formatted_date():
        current_datetime = datetime.now()
        current_date = current_datetime.strftime("%d/%m/%Y")
        return f'{current_date}'

    