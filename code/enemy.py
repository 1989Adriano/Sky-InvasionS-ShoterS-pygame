#!/usr/bin/python
# -*- coding: utf-8 -*-
import code.const as const
import random
from code.entity import Entity


class Enemy(Entity):
    def __init__(self, name: str, position: tuple):
        """
        Initializes an Enemy entity.
        
        :param name: The name of the enemy (e.g., 'Enemy1', 'Enemy3').
        :param position: The initial (x, y) position of the enemy.
        """
        super().__init__(name, position)
        # Initialize with a random value to prevent enemies from firing simultaneously when spawning.
        self.shot_delay = random.randint(1, const.ENTITY_SHOT_DELAY.get(name, 100))
        self.direction_y = random.choice([-1, 1])

    def move(self):
        """
        Handles enemy movement, including horizontal advancement and vertical (zigzag) patterns.
        Includes clamping logic to keep enemies within vertical screen boundaries.
        """
        # Horizontal Movement
        if self.name in ['Enemy3', 'Enemy4']:
            # Sniper and Enemy4 stop advancing when reaching 75% of the screen
            if self.rect.centerx > const.WIN_WIDTH * 0.75:
                self.position_x -= const.ENTITY_SPEED[self.name]
        else:
            # Other enemies advance linearly
            self.position_x -= const.ENTITY_SPEED[self.name]

        # Vertical Movement for Sniper (3) and ZigZags (4 and 5)
        if self.name in ['Enemy3', 'Enemy4', 'Enemy5']:
            speed_y = const.ENTITY_SPEED[self.name] * (2 if self.name == 'Enemy5' else 1)
            self.position_y += speed_y * self.direction_y

        self.rect.centerx = int(self.position_x)
        self.rect.centery = int(self.position_y)

        # Border lock (Clamping) and Rebound for enemies moving on the Y axis
        # Ajustado para evitar jitter/travamento no topo (rounding + clamp em rect).
        if self.name in ['Enemy3', 'Enemy4', 'Enemy5']:
            half_h = self.rect.height / 2
            top_limit = (60 * const.WIN_SCALE)
            bottom_limit = const.WIN_HEIGHT - (10 * const.WIN_SCALE)

            min_center_y = top_limit + half_h + int(1 * const.WIN_SCALE)
            max_center_y = bottom_limit - half_h - int(1 * const.WIN_SCALE)

            # Se por escala/asset os limites ficarem invertidos, normaliza.
            if min_center_y > max_center_y:
                min_center_y, max_center_y = max_center_y, min_center_y

            # Reverte direção com clamp usando position_y (centro), e não rect.top/bottom.
            if self.position_y >= max_center_y:
                self.position_y = max_center_y
                self.direction_y = -1
                # Garante progresso no próximo frame (push mínimo para fora da borda)
                self.position_y += max(1.0, abs(const.ENTITY_SPEED[self.name])) * 0.2
            elif self.position_y <= min_center_y:
                self.position_y = min_center_y
                self.direction_y = 1
                self.position_y -= max(1.0, abs(const.ENTITY_SPEED[self.name])) * 0.2

            self.rect.centery = int(self.position_y)

    
    def shot(self):
        """
        Checks if the enemy's shot delay has passed and, if so, creates a new shot.
        
        :return: A new EnemyShot entity if a shot is fired, otherwise None.
        """
        self.shot_delay -= 1
        if self.shot_delay <= 0:
            self.shot_delay = const.ENTITY_SHOT_DELAY.get(self.name, 100)
            from code.entityFactory import EntityFactory
            return EntityFactory.get_entity(f'{self.name}Shot', position=(self.rect.left - int(10 * const.WIN_SCALE), self.rect.centery))
        return None


class Enemy8(Enemy):
    def __init__(self, name: str, position: tuple):
        """
        Initializes an Enemy8 (Boss) entity.

        :param name: The name of the boss ('Enemy8').
        :param position: The initial (x, y) position of the boss.
        """
        super().__init__(name, position)
        self.direction_y = 1

    # --- Boss movement implementations ---
    def move_boss_legacy(self):
        """Movimento original do boss (mantido como fallback)."""
        # Boss stays on the right side moving up and down
        if self.rect.centerx > const.WIN_WIDTH * 0.8:
            self.position_x -= const.ENTITY_SPEED[self.name]

        self.position_y += const.ENTITY_SPEED[self.name] * 2 * self.direction_y
        self.rect.centerx = int(self.position_x)
        self.rect.centery = int(self.position_y)

        # Boss boundary check with clamping
        if self.rect.bottom >= const.WIN_HEIGHT - (60 * const.WIN_SCALE):
            self.direction_y = -1
            self.position_y = (const.WIN_HEIGHT - (60 * const.WIN_SCALE)) - self.rect.height / 2 - int(1 * const.WIN_SCALE)
            self.rect.centery = int(self.position_y)
        elif self.rect.top <= (60 * const.WIN_SCALE):
            self.direction_y = 1
            self.position_y = (60 * const.WIN_SCALE) + self.rect.height / 2 + int(1 * const.WIN_SCALE)
            self.rect.centery = int(self.position_y)

    def move_boss_stage_safe(self):
        """Movimentação mais robusta para o Boss (evita travar/tela reset)."""
        # Guarantee that internal variables exist to avoid a broken state
        if not hasattr(self, 'position_x'):
            self.position_x = float(self.rect.centerx)
        if not hasattr(self, 'position_y'):
            self.position_y = float(self.rect.centery)
        if self.direction_y not in (-1, 1):
            self.direction_y = 1

        # Width: boss moves in up to a limit and then locks in place
        right_limit = const.WIN_WIDTH * 0.8
        desired_x = self.position_x
        if self.rect.centerx > right_limit:
            desired_x = self.position_x - const.ENTITY_SPEED[self.name]
        self.position_x = desired_x

        # Height: oscillates between top_limit and bottom_limit using clamp on posição_y
        top_limit = 60 * const.WIN_SCALE
        bottom_limit = const.WIN_HEIGHT - (60 * const.WIN_SCALE)

        # position_y represents the center; clamp within bounds considering half-height
        half_h = self.rect.height / 2
        min_center_y = top_limit + half_h + int(1 * const.WIN_SCALE)
        max_center_y = bottom_limit - half_h - int(1 * const.WIN_SCALE)

        # If min > max for some reason (asset/scale), fix it
        if min_center_y > max_center_y:
            min_center_y, max_center_y = max_center_y, min_center_y

        speed = const.ENTITY_SPEED[self.name] * 2
        self.position_y += speed * self.direction_y

        # Reversal by overshoot + clamp
        if self.position_y >= max_center_y:
            self.position_y = max_center_y
            self.direction_y = -1
        elif self.position_y <= min_center_y:
            self.position_y = min_center_y
            self.direction_y = 1

       # Apply to rect
        self.rect.centerx = int(self.position_x)
        self.rect.centery = int(self.position_y)

    def move(self):
        """Atualiza o boss usando o modo stage-safe com fallback para legado."""
        try:
            self.move_boss_stage_safe()
        except Exception:
           # Fallback to avoid game crash if something unexpected occurs
            self.move_boss_legacy()

    def shot(self):
        """
        Checks if the Boss's shot delay has passed and, if so, creates a random shot.
        The Boss can fire two types of shots ('Enemy7Shot' or 'Enemy8Shot').
        
        :return: A new EnemyShot entity if a shot is fired, otherwise None.
        """
        self.shot_delay -= 1
        if self.shot_delay <= 0:
            self.shot_delay = const.ENTITY_SHOT_DELAY.get(self.name, 100)
            # Boss fires two types of shots randomly
            shot_name = random.choice(['Enemy7Shot', 'Enemy8Shot'])
            from code.entityFactory import EntityFactory
            return EntityFactory.get_entity(shot_name, position=(self.rect.left - int(10 * const.WIN_SCALE), self.rect.centery))
        return None
