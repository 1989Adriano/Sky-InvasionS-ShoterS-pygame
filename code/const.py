import pygame


# ------= C
C_BLACK = (0, 0, 0)
C_WHITE = (255, 255, 255)
C_YELLOW = (255, 255, 0)
C_CYAN = (0, 255, 255) # 0,128,128
C_RED = (255, 0, 0)

# ------= E
EVENTY_ENEMY_SPAWN = pygame.USEREVENT + 1
EVENTY_TIMEOUT = pygame.USEREVENT + 2

ENTITY_DAMAGE = {
    # Stages
    'stg1_p0': 0, 'stg1_p1': 0, 'stg1_p2': 0, 'stg1_p3': 0, 'stg1_p4': 0, 'stg1_p5': 0,
    'stg2_p0': 0, 'stg2_p1': 0, 'stg2_p2': 0, 'stg2_p3': 0, 'stg2_p4': 0, 'stg2_p5': 0,
    'stg3_p0': 0, 'stg3_p1': 0, 'stg3_p2': 0, 'stg3_p3': 0, 'stg3_p4': 0, 'stg3_p5': 0,
    'stg4_p0': 0, 'stg4_p1': 0, 'stg4_p2': 0, 'stg4_p3': 0, 'stg4_p4': 0, 'stg4_p5': 0,
    'stg5_p0': 0, 'stg5_p1': 0, 'stg5_p2': 0, 'stg5_p3': 0, 'stg5_p4': 0, 'stg5_p5': 0,
    'stg6_p0': 0, 'stg6_p1': 0, 'stg6_p2': 0, 'stg6_p3': 0, 'stg6_p4': 0, 'stg6_p5': 0,
    'stg7_p0': 0, 'stg7_p1': 0, 'stg7_p2': 0, 'stg7_p3': 0, 'stg7_p4': 0, 'stg7_p5': 0,

    # Damage on collision 
    'Player1': 5,
    'Player2': 5,
    'Player1Shot': 25,
    'Player2Shot': 25,
    # Damage shot
    'Enemy1': 5,    
    'Enemy2': 5,    
    'Enemy3': 10,    
    'Enemy4': 15,    
    'Enemy5': 15,
    'Enemy6': 20,
    'Enemy8': 50,        # High collision damage
    'Enemy5Shot': 30,
    'Enemy1Shot': 20,
    'Enemy2Shot': 15,
    'Enemy3Shot': 15,
    'Enemy4Shot': 25,    
    'Enemy6Shot': 35,

    # Boss Shot    
    'Enemy7Shot': 20,   # Fast shot
    'Enemy8Shot': 40,   # Heavy shot
}

ENTITY_SCORE = {
    'stg1_p0': 0, 'stg1_p1': 0, 'stg1_p2': 0, 'stg1_p3': 0, 'stg1_p4': 0, 'stg1_p5': 0,
    'stg2_p0': 0, 'stg2_p1': 0, 'stg2_p2': 0, 'stg2_p3': 0, 'stg2_p4': 0, 'stg2_p5': 0,
    'stg3_p0': 0, 'stg3_p1': 0, 'stg3_p2': 0, 'stg3_p3': 0, 'stg3_p4': 0, 'stg3_p5': 0,
    'stg4_p0': 0, 'stg4_p1': 0, 'stg4_p2': 0, 'stg4_p3': 0, 'stg4_p4': 0, 'stg4_p5': 0,
    'stg5_p0': 0, 'stg5_p1': 0, 'stg5_p2': 0, 'stg5_p3': 0, 'stg5_p4': 0, 'stg5_p5': 0,
    'stg6_p0': 0, 'stg6_p1': 0, 'stg6_p2': 0, 'stg6_p3': 0, 'stg6_p4': 0, 'stg6_p5': 0,
    'stg7_p0': 0, 'stg7_p1': 0, 'stg7_p2': 0, 'stg7_p3': 0, 'stg7_p4': 0, 'stg7_p5': 0,

    'Player1': 0,    
    'Player2': 0,

    'Player1Shot': 0,
    'Player2Shot': 0,
    
    # Enemies
    'Enemy1Shot': 0,
    'Enemy2Shot': 0,
    'Enemy3Shot': 0,
    'Enemy4Shot': 0,
    'Enemy5Shot': 0,
    'Enemy6Shot': 0,
    'Enemy7Shot': 0,
    'Enemy8Shot': 0,
    
    # Score Points Enemies
    'Enemy1': 10,    
    'Enemy2': 20,    
    'Enemy3': 30,
    'Enemy4': 50,
    'Enemy5': 100,
    'Enemy6': 150,
    'Enemy8': 1000,    
}

# Stages IMG
ENTITY_SPEED = {
    'stg1_p0': 0.0,  # background
    'stg1_p1': 0.0,  # layout score
    'stg1_p2': 0.2,  # cloud
    'stg1_p3': 0.3,  # mountain
    'stg1_p4': 0.3,  
    'stg1_p5': 0.5,    

    'stg2_p0': 0.0,  # background
    'stg2_p1': 0.0,  # layout score
    'stg2_p2': 0.2,  # cloud
    'stg2_p3': 0.3,  # mountain
    'stg2_p4': 0.3,  
    'stg2_p5': 0.5,

    'stg3_p0': 0.0, # background
    'stg3_p1': 0.0, # layout score
    'stg3_p2': 0.2, # cloud
    'stg3_p3': 0.3, # mountain
    'stg3_p4': 0.3,
    'stg3_p5': 0.5,

    'stg4_p0': 0.0, # background
    'stg4_p1': 0.0, # layout score
    'stg4_p2': 0.5, # sun
    'stg4_p3': 0.3,
    'stg4_p4': 0.3, # mountain
    'stg4_p5': 0.5,

    'stg5_p0': 0.0, # background
    'stg5_p1': 0.0, # layout score
    'stg5_p2': 0.5, # cloud
    'stg5_p3': 0.3, # mountain
    'stg5_p4': 0.5, # river
    'stg5_p5': 0.3, # trees

    'stg6_p0': 0.0, # background city
    'stg6_p1': 0.0, # layout score
    'stg6_p2': 0.2, # sun
    'stg6_p3': 0.3, # background micro ships
    'stg6_p4': 0.3,
    'stg6_p5': 0.5, 

    'stg7_p0': 0.0, # background night city
    'stg7_p1': 0.0, # layout score
    'stg7_p2': 0.1, # moon
    'stg7_p3': 0.2, 
    'stg7_p4': 0.4,
    'stg7_p5': 0.6,

    'Player1': 8.0,       # p1 ship speed
    'Player2': 8.0,       # p2 ship speed
    'Player1Shot': 20.0,  # p1 shot speed
    'Player2Shot': 20.0,  # p2 shot speed
    
    # Speed movement
    'Enemy1': 1.0,
    'Enemy2': 1.0,
    'Enemy3': 1.5,
    'Enemy4': 1.0,
    'Enemy5': 2.0,
    'Enemy6': 2.5,

    # Speed shooter
    'Enemy1Shot': 6.0,
    'Enemy2Shot': 6.0, 
    'Enemy3Shot': 10.0,    
    'Enemy4Shot': 4.0,    
    'Enemy5Shot': 10.0,
    'Enemy6Shot': 12.0,

    # BOSS
    'Enemy8': 0.5,     # Slow imposing movement
    'Enemy7Shot': 15.0,
    'Enemy8Shot': 8.0,
}

ENTITY_HEALTH = {
    'stg1_p0': 0, 'stg1_p1': 0, 'stg1_p2': 0, 'stg1_p3': 0, 'stg1_p4': 0, 'stg1_p5': 0,
    'stg2_p1': 0, 'stg2_p2': 0, 'stg2_p3': 0, 'stg2_p0': 0, 'stg2_p4': 0, 'stg2_p5': 0,
    'stg3_p0': 0, 'stg3_p1': 0, 'stg3_p2': 0, 'stg3_p3': 0, 'stg3_p4': 0, 'stg3_p5': 0,
    'stg4_p0': 0, 'stg4_p1': 0, 'stg4_p2': 0, 'stg4_p3': 0, 'stg4_p4': 0, 'stg4_p5': 0,
    'stg5_p0': 0, 'stg5_p1': 0, 'stg5_p2': 0, 'stg5_p3': 0, 'stg5_p4': 0, 'stg5_p5': 0,
    'stg6_p0': 0, 'stg6_p1': 0, 'stg6_p2': 0, 'stg6_p3': 0, 'stg6_p4': 0, 'stg6_p5': 0,
    'stg7_p0': 0, 'stg7_p1': 0, 'stg7_p2': 0, 'stg7_p3': 0, 'stg7_p4': 0, 'stg7_p5': 0,
    
    # Player Health
    'Player1': 100,
    'Player2': 100,
    # Player shot
    'Player1Shot': 1,    
    'Player2Shot': 1,

    # Enemy Health
    'Enemy1': 25,
    'Enemy2': 50,
    'Enemy3': 75,
    'Enemy4': 100,
    'Enemy5': 150,
    'Enemy6': 200,
    'Enemy8': 2200,    # Boss massive health

    # Enemy shot
    'Enemy1Shot': 1,
    'Enemy2Shot': 1,
    'Enemy3Shot': 1,
    'Enemy4Shot': 1,
    'Enemy5Shot': 1,
    'Enemy6Shot': 1,
    'Enemy7Shot': 1,
    'Enemy8Shot': 1,
}

ENTITY_SHOT_DELAY = {
    'stg1_p0': 999,'stg1_p1': 999,'stg1_p2': 999,'stg1_p3': 999,'stg1_p4': 999,'stg1_p5': 999,
    'stg2_p0': 999,'stg2_p1': 999,'stg2_p2': 999,'stg2_p3': 999,'stg2_p4': 999,'stg2_p5': 999,
    'stg3_p0': 999,'stg3_p1': 999,'stg3_p2': 999,'stg3_p3': 999,'stg3_p4': 999,'stg3_p5': 999,
    'stg4_p0': 999,'stg4_p1': 999,'stg4_p2': 999,'stg4_p3': 999,'stg4_p4': 999,'stg4_p5': 999,
    'stg5_p0': 999,'stg5_p1': 999,'stg5_p2': 999,'stg5_p3': 999,'stg5_p4': 999,'stg5_p5': 999,
    'stg6_p0': 999,'stg6_p1': 999,'stg6_p2': 999,'stg6_p3': 999,'stg6_p4': 999,'stg6_p5': 999,
    'stg7_p0': 999,'stg7_p1': 999,'stg7_p2': 999,'stg7_p3': 999,'stg7_p4': 999,'stg7_p5': 999,    
    
    'Player1': 20,
    'Player2': 20,
    'Enemy1': 100,     # Reduced to ~1.6 seconds
    'Enemy2': 150,     # Reduced to ~2.5 seconds
    'Enemy3': 100,
    'Enemy4': 200,
    'Enemy5': 80,
    'Enemy6': 70,
    'Enemy8': 150,      # Increased interval
}

# -----= M
MENU_OPTION = (
    'NEW GAME 1P', 
    'NEW GAME 2P - COOPERATIVE', 
    'NEW GAME 2P - COMPETITIVE', 
    'SCORE',
    'SETTINGS',
    'EXIT'
)

# -----= P
PLAYER_KEY_UP = {'Player1': pygame.K_w, 'Player2': pygame.K_UP}
PLAYER_KEY_DOWN = {'Player1': pygame.K_s, 'Player2': pygame.K_DOWN}
PLAYER_KEY_LEFT = {'Player1': pygame.K_a, 'Player2': pygame.K_LEFT}
PLAYER_KEY_RIGHT = {'Player1': pygame.K_d, 'Player2': pygame.K_RIGHT}
PLAYER_KEY_SHOT = {'Player1': pygame.K_SPACE, 'Player2': pygame.K_RCTRL}
GAME_KEY_PAUSE = pygame.K_p
GAME_KEY_MENU = pygame.K_m

# -----= W
# Window Game
WIN_WIDTH = 1400
WIN_HEIGHT = 700

# -----= S
SCORE_POS = {
    'Title': (WIN_WIDTH / 2,  140),
    'EnterName': (WIN_WIDTH / 2,  220),
    'Label': (WIN_WIDTH / 2,  230),
    'Name': (WIN_WIDTH / 2,  380),
    0: (WIN_WIDTH / 2, 280),
    1: (WIN_WIDTH / 2,  320),
    2: (WIN_WIDTH / 2,  360),
    3: (WIN_WIDTH / 2,  400),
    4: (WIN_WIDTH / 2,  440),
    5: (WIN_WIDTH / 2,  480),
    6: (WIN_WIDTH / 2,  520),
    7: (WIN_WIDTH / 2,  560),
    8: (WIN_WIDTH / 2,  600),
    9: (WIN_WIDTH / 2,  640),
    'Back': (WIN_WIDTH / 2, WIN_HEIGHT - 25),
}

# Default game volume
SOUND_VOLUME = 0.5
SPAWN_TIME_ENEMY = 5000 # 5 seconds
STAGE_TIME = 60000 # 60 seconds

# ----= T
TIMEOUT_STEP = 100 # 100ms
