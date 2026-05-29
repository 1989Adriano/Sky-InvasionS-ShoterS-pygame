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
    'stage4_pt0': 0,
    'stage4_pt1': 0,
    'stage4_pt2': 0,
    'stage4_pt3': 0,
    'stage4_pt4': 0,
    'stage4_pt5': 0,
    'stage5_pt0': 0,
    'stage5_pt1': 0,
    'stage5_pt2': 0,
    'stage5_pt3': 0,
    'stage5_pt4': 0,
    'stage5_pt5': 0,
    'stage6_pt0': 0,
    'stage6_pt1': 0,
    'stage6_pt2': 0,
    'stage6_pt3': 0,
    'stage6_pt4': 0,
    'stage6_pt5': 0,
    'stage7_pt0': 0,
    'stage7_pt1': 0,
    'stage7_pt2': 0,
    'stage7_pt3': 0,
    'stage7_pt4': 0,
    'stage7_pt5': 0,

    'Player1': 1,       # Damage on collision
    'Player1Shot': 25,
    'Player2': 1,       # Damage on collision
    'Player2Shot': 25,
    'Enemy1': 1,
    'Enemy1Shot': 20,
    'Enemy2': 1,
    'Enemy2Shot': 15,
    'Enemy3': 1,
    'Enemy3Shot': 15,
    'Enemy4': 2,
    'Enemy4Shot': 25,
    'Enemy5': 3,
    'Enemy5Shot': 30,
    'Enemy6': 4,
    'Enemy6Shot': 35,
    'Enemy8': 5,        # High collision damage
    'Enemy7Shot': 20,   # Fast shot
    'Enemy8Shot': 40,   # Heavy shot
}

ENTITY_SCORE = {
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
    'stage4_pt0': 0,
    'stage4_pt1': 0,
    'stage4_pt2': 0,
    'stage4_pt3': 0,
    'stage4_pt4': 0,
    'stage4_pt5': 0,
    'stage5_pt0': 0,
    'stage5_pt1': 0,
    'stage5_pt2': 0,
    'stage5_pt3': 0,
    'stage5_pt4': 0,
    'stage5_pt5': 0,
    'stage6_pt0': 0,
    'stage6_pt1': 0,
    'stage6_pt2': 0,
    'stage6_pt3': 0,
    'stage6_pt4': 0,
    'stage6_pt5': 0,
    'stage7_pt0': 0,
    'stage7_pt1': 0,
    'stage7_pt2': 0,
    'stage7_pt3': 0,
    'stage7_pt4': 0,
    'stage7_pt5': 0,

    'Player1': 0,
    'Player1Shot': 0,
    'Player2': 0,
    'Player2Shot': 0,
    
    # Enemies
    'Enemy1Shot': 0,
    'Enemy2Shot': 0,
    'Enemy5Shot': 0,
    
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
    'stage1_pt0': 0.0,  # background
    'stage1_pt1': 0.0,  # layout score
    'stage1_pt2': 0.2,  # cloud
    'stage1_pt3': 0.3,  # mountain
    'stage1_pt4': 0.3,  
    'stage1_pt5': 0.5,    

    'stage2_pt0': 0.0,  # background
    'stage2_pt1': 0.0,  # layout score
    'stage2_pt2': 0.2,  # cloud
    'stage2_pt3': 0.3,  # mountain
    'stage2_pt4': 0.3,  
    'stage2_pt5': 0.5,

    'stage3_pt0': 0.0, # background
    'stage3_pt1': 0.0, # layout score
    'stage3_pt2': 0.2, # cloud
    'stage3_pt3': 0.3, # mountain
    'stage3_pt4': 0.3,
    'stage3_pt5': 0.5,

    'stage4_pt0': 0.0, # background
    'stage4_pt1': 0.0, # layout score
    'stage4_pt2': 0.5, # sun
    'stage4_pt3': 0.3,
    'stage4_pt4': 0.3, # mountain
    'stage4_pt5': 0.5,

    'stage5_pt0': 0.0, # background
    'stage5_pt1': 0.0, # layout score
    'stage5_pt2': 0.5, # cloud
    'stage5_pt3': 0.3, # mountain
    'stage5_pt4': 0.5, # river
    'stage5_pt5': 0.3, # trees

    'stage6_pt0': 0.0, # background city
    'stage6_pt1': 0.0, # layout score
    'stage6_pt2': 0.2, # sun
    'stage6_pt3': 0.3, # background micro ships
    'stage6_pt4': 0.3,
    'stage6_pt5': 0.5, 

    'stage7_pt0': 0.0, # background night city
    'stage7_pt1': 0.0, # layout score
    'stage7_pt2': 0.1, # moon
    'stage7_pt3': 0.2, 
    'stage7_pt4': 0.4,
    'stage7_pt5': 0.6,

    'Player1': 8.0,       # p1 ship speed
    'Player2': 8.0,       # p2 ship speed
    'Player1Shot': 20.0,  # p1 shot speed
    'Player2Shot': 20.0,  # p2 shot speed
    
    # Speed movement
    'Enemy1': 1.0,
    'Enemy2': 1.0,
    'Enemy3': 1.5,
    'Enemy4': 1.0,
    'Enemy5': 2.5,
    'Enemy6': 3.0,

    # Speed shooter
    'Enemy1Shot': 6.0,   
    'Enemy2Shot': 6.0,   #   
    'Enemy3Shot': 10.0,    
    'Enemy4Shot': 4.0,    
    'Enemy5Shot': 12.0,
    'Enemy6Shot': 14.0,

    # BOSS
    'Enemy8': 0.5,     # Slow imposing movement
    'Enemy7Shot': 15.0,
    'Enemy8Shot': 8.0,
}

ENTITY_HEALTH = {
    'stage1_pt0': 0, 'stage1_pt1': 0, 'stage1_pt2': 0, 'stage1_pt3': 0,
    'stage1_pt4': 0,
    'stage1_pt5': 0,
    'stage2_pt1': 0,
    'stage2_pt2': 0,
    'stage2_pt3': 0,
    'stage2_pt0': 0,
    'stage2_pt4': 0,
    'stage2_pt5': 0,
    'stage3_pt0': 0,
    'stage3_pt1': 0,
    'stage3_pt2': 0,
    'stage3_pt3': 0,
    'stage3_pt4': 0,
    'stage3_pt5': 0,
    'stage4_pt0': 0,
    'stage4_pt1': 0,
    'stage4_pt2': 0,
    'stage4_pt3': 0,
    'stage4_pt4': 0,
    'stage4_pt5': 0,
    'stage5_pt0': 0,
    'stage5_pt1': 0,
    'stage5_pt2': 0,
    'stage5_pt3': 0,
    'stage5_pt4': 0,
    'stage5_pt5': 0,
    'stage6_pt0': 0,
    'stage6_pt1': 0,
    'stage6_pt2': 0,
    'stage6_pt3': 0,
    'stage6_pt4': 0,
    'stage6_pt5': 0,
    'stage7_pt0': 0,
    'stage7_pt1': 0,
    'stage7_pt2': 0,
    'stage7_pt3': 0,
    'stage7_pt4': 0,
    'stage7_pt5': 0,

    # Player Health
    'Player1': 100,
    'Player2': 100,
    # Player shot
    'Player1Shot': 1,    
    'Player2Shot': 1,

    # Enemy Health
    'Enemy1': 40,        
    'Enemy2': 50,      # Enemy health      
    'Enemy3': 60,    
    'Enemy4': 150,    
    'Enemy5': 200,    
    'Enemy6': 300,    
    'Enemy8': 2000,    # Boss massive health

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
    'stage4_pt0': 999,
    'stage4_pt1': 999,
    'stage4_pt2': 999,
    'stage4_pt3': 999,
    'stage4_pt4': 999,
    'stage4_pt5': 999,
    'stage5_pt0': 999,
    'stage5_pt1': 999,
    'stage5_pt2': 999,
    'stage5_pt3': 999,
    'stage5_pt4': 999,
    'stage5_pt5': 999,
    'stage6_pt0': 999,
    'stage6_pt1': 999,
    'stage6_pt2': 999,
    'stage6_pt3': 999,
    'stage6_pt4': 999,
    'stage6_pt5': 999,
    'stage7_pt0': 999,
    'stage7_pt1': 999,
    'stage7_pt2': 999,
    'stage7_pt3': 999,
    'stage7_pt4': 999,
    'stage7_pt5': 999,

    'Player1': 20,
    'Player2': 20,
    'Enemy1': 100,     # Reduced to ~1.6 seconds
    'Enemy2': 150,     # Reduced to ~2.5 seconds
    'Enemy3': 100,
    'Enemy4': 250,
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
WIN_WIDTH = 1400
WIN_HEIGHT = 700

# -----= S
SPAWN_TIME_ENEMY = 5000 # 5 seconds
STAGE_TIME = 60000 # 60 seconds

# Position text Rank Score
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

# Default game volume (increased from 20% to 50%)
SOUND_VOLUME = 0.5

# ----= T
TIMEOUT_STEP = 100 # 100ms
