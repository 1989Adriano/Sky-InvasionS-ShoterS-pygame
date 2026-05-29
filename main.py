import pygame
from code.game import Game

# Start the game without window CMD
game = Game(display_flags=pygame.NOFRAME)
game.run()