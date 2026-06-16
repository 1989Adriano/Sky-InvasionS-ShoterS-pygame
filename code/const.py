import pygame


# --- Window Settings ---
# Window Game - Defined at the top to avoid NameError
WIN_SCALE = 0.5
WIN_WIDTH = int(1400 * WIN_SCALE)
WIN_HEIGHT = int(700 * WIN_SCALE)

# --- VALUES FOR SCALE 1.0 (1400x700) - Restored to original defaults
F_TITLE_10 = 130
F_SUB_10 = 70
F_MENU_10 = 25
F_SCORE_T_10 = 100
F_SCORE_10 = 25
F_HEADER_10 = 45
F_HEALTH_10 = 20
F_WIN_10 = 100
F_SET_T_10 = 100
F_BACK_10 = 55
F_STAGE_10 = 150
F_PAUSE_10 = 80
F_PAUSE_B_10 = 30
F_HUD_FPS_10 = 15
F_HUD_TXT_10 = 28
F_SCORE_MSG_10 = 20
HUD_POS_Y_10 = 22
HUD_POS_P1_10 = 450
HUD_POS_TIME_10 = 700
HUD_POS_P2_10 = 950
F_SCORE_I_10 = 100

# --- VALUES FOR SCALE 0.5 (700x350) - Slightly reduced for testing
F_TITLE_05 = 65
F_SUB_05 = 35
F_MENU_05 = 18
F_SCORE_T_05 = 60
F_SCORE_05 = 18
F_HEADER_05 = 22
F_HEALTH_05 = 14
F_WIN_05 = 50
F_SET_T_05 = 70
F_BACK_05 = 40
F_STAGE_05 = 80
F_PAUSE_05 = 40
F_PAUSE_B_05 = 18
F_HUD_FPS_05 = 15
F_HUD_TXT_05 = 14
F_SCORE_MSG_05 = 14
HUD_POS_Y_05 = 10
HUD_POS_P1_05 = 220
HUD_POS_TIME_05 = 350
HUD_POS_P2_05 = 480
F_SCORE_I_05 = 35

# Active Variables (Game uses these, and Settings updates them)
FONT_SIZE_TITLE_MAIN = F_TITLE_05
FONT_SIZE_TITLE_SUB = F_SUB_05
FONT_SIZE_MENU = F_MENU_05
FONT_SIZE_SCORE_TITLE = F_SCORE_T_05
FONT_SIZE_SCORE = F_SCORE_05
FONT_SIZE_HEADER = F_HEADER_05
FONT_SIZE_HEALTH = F_HEALTH_05
FONT_SIZE_WIN_LOSE = F_WIN_05
FONT_SIZE_SETTINGS_TITLE = F_SET_T_05
FONT_SIZE_BACK = F_BACK_05
FONT_SIZE_STAGE = F_STAGE_05
FONT_SIZE_PAUSE = F_PAUSE_05
FONT_SIZE_PAUSE_BACK = F_PAUSE_B_05
FONT_SIZE_HUD_FPS = F_HUD_FPS_05
FONT_SIZE_HUD_TEXT = F_HUD_TXT_05
FONT_SIZE_SCORE_MSG = F_SCORE_MSG_05
FONT_SIZE_SCORE_INPUT = F_SCORE_I_05
HUD_POS_Y = HUD_POS_Y_05
HUD_POS_P1 = HUD_POS_P1_05
HUD_POS_TIME = HUD_POS_TIME_05
HUD_POS_P2 = HUD_POS_P2_05

# --- Colors ---
C_BLACK = (0, 0, 0)
C_WHITE = (255, 255, 255)
C_YELLOW = (255, 255, 0)
C_CYAN = (0, 255, 255)
C_RED = (255, 0, 0)

# --- Custom Events ---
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
    'Player1': 1,
    'Player2': 1,
    'Player1Shot': 25,
    'Player2Shot': 25,
    # Damage shot
    'Enemy1': 1,    
    'Enemy2': 1,    
    'Enemy3': 5,    
    'Enemy4': 10,    
    'Enemy5': 10,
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

# Entity Speed Settings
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

    'Player1': 8.0 * WIN_SCALE,       # p1 ship speed
    'Player2': 8.0 * WIN_SCALE,       # p2 ship speed
    'Player1Shot': 20.0 * WIN_SCALE,  # p1 shot speed
    'Player2Shot': 20.0 * WIN_SCALE,  # p2 shot speed
    
    # Speed movement
    'Enemy1': 1.0 * WIN_SCALE,
    'Enemy2': 1.0 * WIN_SCALE,
    'Enemy3': 1.5 * WIN_SCALE, # Sniper
    'Enemy4': 1.5 * WIN_SCALE, # Now moves like Enemy3
    'Enemy5': 2.0 * WIN_SCALE,
    'Enemy6': 2.5 * WIN_SCALE,

    # Speed shooter
    'Enemy1Shot': 6.0 * WIN_SCALE,
    'Enemy2Shot': 6.0 * WIN_SCALE, 
    'Enemy3Shot': 10.0 * WIN_SCALE,    
    'Enemy4Shot': 4.0 * WIN_SCALE,    
    'Enemy5Shot': 10.0 * WIN_SCALE,
    'Enemy6Shot': 12.0 * WIN_SCALE,

    # BOSS
    'Enemy8': 0.5 * WIN_SCALE,     # Slow imposing movement
    'Enemy7Shot': 15.0 * WIN_SCALE,
    'Enemy8Shot': 8.0 * WIN_SCALE,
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
    'Enemy8': 2400,    # Boss massive health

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

# --- Menu Options ---
MENU_OPTION = (
    'NEW GAME 1P', 
    'NEW GAME 2P - COOPERATIVE', 
    'NEW GAME 2P - COMPETITIVE', 
    'SCORE',
    'SETTINGS',
    'EXIT'
)

# --- Key Bindings ---
PLAYER_KEY_UP = {'Player1': pygame.K_w, 'Player2': pygame.K_UP}
PLAYER_KEY_DOWN = {'Player1': pygame.K_s, 'Player2': pygame.K_DOWN}
PLAYER_KEY_LEFT = {'Player1': pygame.K_a, 'Player2': pygame.K_LEFT}
PLAYER_KEY_RIGHT = {'Player1': pygame.K_d, 'Player2': pygame.K_RIGHT}
PLAYER_KEY_SHOT = {'Player1': pygame.K_SPACE, 'Player2': pygame.K_RCTRL}
GAME_KEY_PAUSE = pygame.K_p
GAME_KEY_MENU = pygame.K_m

# --- UI Positions ---
SCORE_POS = {
    'Title': (WIN_WIDTH / 2, 60),
    'EnterName': (WIN_WIDTH / 2, 120),
    'Label': (WIN_WIDTH / 2, 105),
    'Name': (WIN_WIDTH / 2, 200),
    0: (WIN_WIDTH / 2, 125),
    1: (WIN_WIDTH / 2, 145),
    2: (WIN_WIDTH / 2, 165),
    3: (WIN_WIDTH / 2, 185),
    4: (WIN_WIDTH / 2, 205),
    5: (WIN_WIDTH / 2, 225),
    6: (WIN_WIDTH / 2, 245),
    7: (WIN_WIDTH / 2, 265),
    8: (WIN_WIDTH / 2, 285),
    9: (WIN_WIDTH / 2, 305),
    'Back': (WIN_WIDTH / 2, WIN_HEIGHT - 25),
    'WinLose': (WIN_WIDTH / 2, WIN_HEIGHT / 2),
}

# Default game volumes (Separated for balance)
MUSIC_VOLUME = 0.3
SFX_VOLUME = 0.7
SPAWN_TIME_ENEMY = 5000 # 5 seconds
STAGE_TIME = 30000      # 60 seconds
TIMEOUT_STEP = 100      # 100ms
