import pygame


# ------= C
C_BLACK = (0, 0, 0)
C_WHITE = (255, 255, 255)
C_YELLOW = (255, 255, 0)
C_ORANGE = (255, 165, 0)
C_CYAN = (0, 255, 255) # 0,128,128
C_RED = (255, 0, 0)


# ------= E
EVENTY_ENEMY_SPAWN = pygame.USEREVENT + 1
EVENTY_TIMEOUT = pygame.USEREVENT + 2

ENTITY_DAMAGE = {
    # Stages
    'stage1_pt0': 0,
    'stage1_pt1': 0,
    'stage1_pt2': 0,
    'stage1_pt3': 0,
    'stage1_pt4': 0,
    'stage1_pt5': 0,
    'stage2_pt0': 0,
    'stage2_pt1': 0,
    'stage2_pt2': 0,
    'stage2_pt3': 0,
    'stage2_pt4': 0,
    'stage2_pt5': 0,
    'stage3_pt0': 0,
    'stage3_pt1': 0,
    'stage3_pt2': 0,
    'stage3_pt3': 0,
    'stage3_pt4': 0,
    'stage3_pt5': 0,

    'Player1': 1,           # Damage in colision
    'Player1Shot': 25,
    'Player2': 1,           # Damage in colision
    'Player2Shot': 25,
    'Enemy1': 1,
    'Enemy1Shot': 20,
    'Enemy2': 1,
    'Enemy2Shot': 15,
}

ENTITY_SCORE ={
    'stage1_pt0': 0,
    'stage1_pt1': 0,
    'stage1_pt2': 0,
    'stage1_pt3': 0,
    'stage1_pt4': 0,
    'stage1_pt5': 0,
    'stage2_pt0': 0,
    'stage2_pt1': 0,
    'stage2_pt2': 0,
    'stage2_pt3': 0,
    'stage2_pt4': 0,
    'stage2_pt5': 0,
    'stage3_pt0': 0,
    'stage3_pt1': 0,
    'stage3_pt2': 0,
    'stage3_pt3': 0,
    'stage3_pt4': 0,
    'stage3_pt5': 0,

    'Player1': 0,
    'Player1Shot': 0,
    'Player2': 0,
    'Player2Shot': 0,
    
    # Enemies
    'Enemy1': 10,
    'Enemy1Shot': 0,
    'Enemy2': 20,
    'Enemy2Shot': 0,
}

ENTITY_SPEED = {
    'stage1_pt0': 0,
    'stage1_pt1': 1,
    'stage1_pt2': 2,
    'stage1_pt3': 3,
    'stage1_pt4': 4,
    'stage1_pt5': 5,

    'stage2_pt0': 0,
    'stage2_pt1': 1,
    'stage2_pt2': 2,
    'stage2_pt3': 3,
    'stage2_pt4': 4,
    'stage2_pt5': 5,

    'stage3_pt0': 0,
    'stage3_pt1': 1,
    'stage3_pt2': 2,
    'stage3_pt3': 3,
    'stage3_pt4': 4,
    'stage3_pt5': 5,

    'Player1': 8,       
    'Player2': 8,
    'Player1Shot': 15,  # Speed shooter player 1
    'Player2Shot': 15,  # Speed shooter player 2
    
    'Enemy1': 1,
    'Enemy2': 1,
    'Enemy1Shot': 6,   # Speed shooter enemy 1
    'Enemy2Shot': 6,   # Speed shooter enemy 2

    'Enemy3': 1,
    'Enemy4': 1,
    'Enemy5': 1,
}

ENTITY_HEALTH = {
    'stage1_pt0': 1,
    'stage1_pt1': 1,
    'stage1_pt2': 1,
    'stage1_pt3': 1,
    'stage1_pt4': 1,
    'stage1_pt5': 1,
    'stage2_pt1': 1,
    'stage2_pt2': 1,
    'stage2_pt3': 1,
    'stage2_pt0': 1,
    'stage2_pt4': 1,
    'stage2_pt5': 1,
    'stage3_pt0': 1,
    'stage3_pt1': 1,
    'stage3_pt2': 1,
    'stage3_pt3': 1,
    'stage3_pt4': 1,
    'stage3_pt5': 1,
    'Player1': 100,
    'Player1Shot': 1,
    'Player2': 100,
    'Player2Shot': 1,

    'Enemy1': 40,
    'Enemy1Shot': 1,    
    'Enemy2': 50,       # Health enemy
    'Enemy2Shot': 1,   # Damage shoot
}

ENTITY_SHOT_DELAY = {
    'stage1_pt0': 999,
    'stage1_pt1': 999,
    'stage1_pt2': 999,
    'stage1_pt3': 999,
    'stage1_pt4': 999,
    'stage1_pt5': 999,


    'stage2_pt0': 999,
    'stage2_pt1': 999,
    'stage2_pt2': 999,
    'stage2_pt3': 999,
    'stage2_pt4': 999,
    'stage2_pt5': 999,
    'stage3_pt0': 999,
    'stage3_pt1': 999,
    'stage3_pt2': 999,
    'stage3_pt3': 999,
    'stage3_pt4': 999,
    'stage3_pt5': 999,

    'Player1': 20,
    'Player2': 20,
    'Enemy1': 100,     # Reduzido para ~1.6 segundos
    'Enemy2': 150,     # Reduzido para ~2.5 segundos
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
PLAYER_KEY_SHOT = {'Player1': pygame.K_SPACE, 'Player2': pygame.K_RCTRL}

# -----= S
SPAWN_TIME_ENEMY = 4000 # 4 seconds
STAGE_TIME = 60000 # 60 seconds

# T
TIMEOUT_STEP = 100 # 100ms

# -----= W
WIN_WIDTH = 1200
WIN_HEIGHT = 700
