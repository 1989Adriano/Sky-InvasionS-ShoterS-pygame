import pygame


# Start System
pygame.init()

# Size Scream/Window
window = pygame.display.set_mode(size=(1200, 700))

while True:
    # Check for all events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit() # close window
            quit() # end pygamegit


     