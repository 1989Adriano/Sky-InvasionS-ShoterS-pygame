import pygame


# ------= C
COLOR_TEXT_MENU = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_YELLOW = (255, 255, 0)

# ------= E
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


    'Player1Shoot': 15,  # Speed shooter player 1
    'Player2Shoot': 15,  # Speed shooter player 2
    
    'Enemy1': 2,
    'Enemy2': 1,
    

    'Enemy1Shoot': 6,   # Speed shooter enemy 1
    'Enemy2Shoot': 6,   # Speed shooter enemy 2

    'Enemy3': 5,
    'Enemy4': 2,
    'Enemy5': 2,
}

ENTITY_HEALTH = {
    'Player1': 100,
    'Player1_shoot': 2,
    'Player2': 100,
    'Player2_shoot': 1,

    'Enemy1': 40,
    'Enemy1_shot': 1,    
    'Enemy2': 50,       # Health enemy
    'Enemy2_shot': 2,   # Damage shoot
}

ENTITY_SHOT_DELAY = {
    'stage1_pt0': 999,
    'stage1_pt1': 999,
    'stage1_pt2': 999,
    'stage1_pt3': 999,
    'stage1_pt4': 999,
    'stage1_pt5': 999,
    'Player1': 20,
    'Player2': 20,
    'Enemy1': 100,     # + is more slow
    'Enemy2': 200,    
}

# -----= M
MENU_OPTION = (
    'NEW GAME 1P', 
    'NEW GAME 2P - COOPERATIVE', 
    'NEW GAME 2P - COMPETITIVE', 
    'SCORE', 
    'EXIT'
)

# -----= P
PLAYER_KEY_UP = {'Player1': pygame.K_w, 'Player2': pygame.K_UP}
PLAYER_KEY_DOWN = {'Player1': pygame.K_s, 'Player2': pygame.K_DOWN}
PLAYER_KEY_LEFT = {'Player1': pygame.K_a, 'Player2': pygame.K_LEFT}
PLAYER_KEY_RIGHT = {'Player1': pygame.K_d, 'Player2': pygame.K_RIGHT}
PLAYER_KEY_SHOOT = {'Player1': pygame.K_SPACE, 'Player2': pygame.K_RCTRL}

# -----= S
SPAWN_TIME_ENEMY = 4000 # 4 seconds

# -----= W
WIN_WIDTH = 1200
WIN_HEIGHT = 700
