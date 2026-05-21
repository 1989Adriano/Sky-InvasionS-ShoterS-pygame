# C
import pygame

# C
COLOR_TEXT_MENU = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_YELLOW = (255, 255, 0)

# E
EVENTY_ENEMY_SPAWN = pygame.USEREVENT + 1
ENTITY_SPEED = {
    'stage1_pt0': 0,
    'stage1_pt1': 1,
    'stage1_pt2': 2,
    'stage1_pt3': 3,
    'stage1_pt4': 4,
    'stage1_pt5': 5,
    'Player1': 8,
    'Player2': 8,
    'Enemy1': 2,   # Aeronave Hunter
    'Enemy2': 1,
    'Enemy3': 5,
    'Enemy4': 2,
    'Enemy5': 2,
}

# M
MENU_OPTION = (
    'NEW GAME 1P', 
    'NEW GAME 2P - COOPERATIVE', 
    'NEW GAME 2P - COMPETITIVE', 
    'SCORE', 
    'EXIT'
)

# P
# Player Keys
PLAYER_KEY_UP = {'Player1': pygame.K_w, 'Player2': pygame.K_UP}
PLAYER_KEY_DOWN = {'Player1': pygame.K_s, 'Player2': pygame.K_DOWN}
PLAYER_KEY_LEFT = {'Player1': pygame.K_a, 'Player2': pygame.K_LEFT}
PLAYER_KEY_RIGHT = {'Player1': pygame.K_d, 'Player2': pygame.K_RIGHT}

# S
SPAWN_TIME_ENEMY = 4000 # 4 seconds

# W
WIN_WIDTH = 1200
WIN_HEIGHT = 700