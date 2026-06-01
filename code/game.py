#!/usr/bin/python
# -*- coding: utf-8 -*-
import os
import sys
import pygame
from .menu import Menu, MENU_OPTION
from .const import WIN_WIDTH, WIN_HEIGHT, SOUND_VOLUME, PLAYER_KEY_UP, PLAYER_KEY_DOWN, PLAYER_KEY_LEFT, PLAYER_KEY_RIGHT, PLAYER_KEY_SHOT, C_WHITE, C_YELLOW
from .level import Level
from .score import Score
from .settings import Settings


class Game:
    def __init__(self, display_flags=0):
        # Initialize Pygame system
        pygame.init()
        pygame.mixer.music.set_volume(SOUND_VOLUME)
        # Set screen/window size, game without window CMD
        self.window = pygame.display.set_mode(size=(WIN_WIDTH, WIN_HEIGHT), flags=display_flags)
        if getattr(sys, 'frozen', False):          
            base_dir = os.path.dirname(sys.executable)
        else:         
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))            
        self.asset_path = os.path.join(base_dir, "asset")
        self.score = Score(self.window)
        self.menu = Menu(self.window)

    def play_intro(self):
        clock = pygame.time.Clock()
        font = pygame.font.SysFont("Lucida Sans Unicode", 25)
        
        # Prepare separate command lists
        p1_commands = [
            "PLAYER 1",
            f"UP: {pygame.key.name(PLAYER_KEY_UP['Player1']).upper()}",
            f"DOWN: {pygame.key.name(PLAYER_KEY_DOWN['Player1']).upper()}",
            f"LEFT: {pygame.key.name(PLAYER_KEY_LEFT['Player1']).upper()}",
            f"RIGHT: {pygame.key.name(PLAYER_KEY_RIGHT['Player1']).upper()}",
            f"SHOT: {pygame.key.name(PLAYER_KEY_SHOT['Player1']).upper()}"
        ]
        p2_commands = [
            "PLAYER 2",
            f"UP: {pygame.key.name(PLAYER_KEY_UP['Player2']).upper()}",
            f"DOWN: {pygame.key.name(PLAYER_KEY_DOWN['Player2']).upper()}",
            f"LEFT: {pygame.key.name(PLAYER_KEY_LEFT['Player2']).upper()}",
            f"RIGHT: {pygame.key.name(PLAYER_KEY_RIGHT['Player2']).upper()}",
            f"SHOT: {pygame.key.name(PLAYER_KEY_SHOT['Player2']).upper()}"
        ]

        cv2_available = False
        video = None
        try:
            import cv2
            video_path = os.path.join(self.asset_path, "abertura.mp4")
            video = cv2.VideoCapture(video_path)
            if video.isOpened(): cv2_available = True
        except ImportError:
            pass

        # Clear residual events and wait for the user to release the ENTER key from the menu
        pygame.event.clear()
        waiting_release = True

        while True:
            frame_to_draw = None
            if cv2_available and video:
                ret, frame = video.read()
                if ret:                    
                    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                    height, width, _ = frame.shape
                    video_surf = pygame.image.frombuffer(frame.tobytes(), (width, height), "RGB")
                    frame_to_draw = pygame.transform.scale(video_surf, (WIN_WIDTH, WIN_HEIGHT))
                else:
                    # End of video: reset to the beginning to create an infinite loop
                    video.set(cv2.CAP_PROP_POS_FRAMES, 0)
                    continue

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    if video: video.release()
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYUP:
                    waiting_release = False # User released the menu key
                if event.type == pygame.KEYDOWN and not waiting_release and event.key == pygame.K_RETURN: 
                    if video: video.release()
                    pygame.mixer.music.stop()
                    return

            if frame_to_draw:
                self.window.blit(frame_to_draw, (0, 0))
            else:
                # If no video, fill with a background color for the command screen
                self.window.fill((30, 30, 50)) # Deep dark blue
            
            # Draw Player 1 List (Further left)
            for i, line in enumerate(p1_commands):
                color = C_YELLOW if i == 0 else C_WHITE
                txt = font.render(line, True, color)
                self.window.blit(txt, (WIN_WIDTH // 8 - txt.get_width() // 2, WIN_HEIGHT - 220 + (i * 30)))

            # Draw Player 2 List (Further right)
            for i, line in enumerate(p2_commands):
                color = C_YELLOW if i == 0 else C_WHITE
                txt = font.render(line, True, color)
                self.window.blit(txt, (7 * WIN_WIDTH // 8 - txt.get_width() // 2, WIN_HEIGHT - 220 + (i * 30)))

            # Continue Message (Footer)
            footer_txt = font.render("PRESS ENTER TO CONTINUE", True, C_WHITE)
            self.window.blit(footer_txt, (WIN_WIDTH // 2 - footer_txt.get_width() // 2, WIN_HEIGHT - 40))

            pygame.display.flip()
            clock.tick(30)        

    def play_startup_video(self):
        cv2_available = False
        video = None
        try:
            import cv2
            video_path = os.path.join(self.asset_path, "acp_logo.mp4")
            video = cv2.VideoCapture(video_path)
            if video.isOpened(): cv2_available = True
        except ImportError:
            pass

        if cv2_available and video:
            try:
                # Loading the specific audio file provided for the startup/logo
                audio_path = os.path.join(self.asset_path, "voz_logo.mp3")
                pygame.mixer.music.load(audio_path)
                pygame.mixer.music.set_volume(1.0)  # Boost volume to 100% for the startup logo
                pygame.mixer.music.play(0)
            except pygame.error:
                pygame.mixer.music.stop() 
            pygame.time.delay(500) # Small delay before video starts
            pygame.event.clear()
            clock = pygame.time.Clock()
            
            while True:
                ret, frame = video.read()
                if not ret: # End of video
                    break
                
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                h, w, _ = frame.shape
                video_surf = pygame.image.frombuffer(frame.tobytes(), (w, h), "RGB")
                frame_to_draw = pygame.transform.scale(video_surf, (WIN_WIDTH, WIN_HEIGHT))
                
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        video.release()
                        pygame.quit()
                        sys.exit()
                    if event.type == pygame.KEYDOWN and (event.key == pygame.K_RETURN or event.key == pygame.K_ESCAPE):
                        video.release()
                        pygame.mixer.music.stop()
                        pygame.mixer.music.set_volume(SOUND_VOLUME)  # Restore default volume
                        return # Skip video
                
                self.window.blit(frame_to_draw, (0, 0))
                pygame.display.flip()
                clock.tick(30)
            video.release() # Release after loop finishes naturally
            pygame.mixer.music.stop()
            pygame.mixer.music.set_volume(SOUND_VOLUME)  # Restore default volume

    def play_other(self):
        cv2_available = False
        video = None
        try:
            import cv2           
            video_path = os.path.join(self.asset_path, "fim.mp4")
            video = cv2.VideoCapture(video_path)
            if video.isOpened(): cv2_available = True
        except ImportError:
            pass

        if cv2_available and video:
            # Stop any previous music before the final video
            pygame.mixer.music.stop()
            pygame.time.delay(500)
            pygame.event.clear()
            clock = pygame.time.Clock()
            while True:
                ret, frame = video.read()
                if not ret:
                    break
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                h, w, _ = frame.shape
                video_surf = pygame.image.frombuffer(frame.tobytes(), (w, h), "RGB")
                frame_to_draw = pygame.transform.scale(video_surf, (WIN_WIDTH, WIN_HEIGHT))
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        video.release()
                        pygame.quit()
                        sys.exit()
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                        video.release()
                        pygame.mixer.music.stop()
                        return
                self.window.blit(frame_to_draw, (0, 0))
                pygame.display.flip()
                clock.tick(30)
            video.release()
            pygame.mixer.music.stop()

    def run(self):
        # Looping Menu Window
        # Play startup video once when the game starts
        self.play_startup_video()

        while True:
            menu_return = self.menu.run()

            # Choice Menu Itens
            if menu_return in [MENU_OPTION[0], MENU_OPTION[1], MENU_OPTION[2]]:
                self.play_intro()
                player_score = [0, 0] # [Player1, Player2]
                all_levels_completed = False
                
                # List of all levels to play in sequence
                levels_to_play = ['Level1', 'Level2', 'Level3', 'Level4', 'Level5', 'Level6', 'Level7']
                
                for level_name in levels_to_play:
                    level = Level(self.window, level_name, menu_return, player_score)
                    if not level.run(player_score): # If player loses or returns to menu
                        all_levels_completed = False
                        break # Exit the level progression loop if player loses or goes to menu
                else: # This 'else' block executes if the loop completes without a 'break'
                    all_levels_completed = True
                    self.play_other()

                # Call the save in the journey finished(winning or losing)
                self.score.save(menu_return, player_score, all_levels_completed)

            elif menu_return == MENU_OPTION[3]:
                self.score.show()           

            elif menu_return == MENU_OPTION[4]:
                settings = Settings(self.window)
                settings.run()

            elif menu_return == MENU_OPTION[5]:
                pygame.quit()
                sys.exit()
            else:
                pass
