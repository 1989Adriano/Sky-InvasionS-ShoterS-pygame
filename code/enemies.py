import pygame
import math
import time

class Enemy(pygame.sprite.Sprite):
    """Base class for all enemies."""
    def __init__(self, pos, groups, player):
        super().__init__(groups)
        self.image = pygame.Surface((40, 40))
        self.rect = self.image.get_rect(topleft=pos)
        
        # Attributes
        self.player = player
        self.health = 100
        self.speed = 2
        self.direction = pygame.math.Vector2()

    def get_player_distance_direction(self):
        """Calculates distance and direction to the player."""
        enemy_vec = pygame.math.Vector2(self.rect.center)
        player_vec = pygame.math.Vector2(self.player.rect.center)
        distance = (player_vec - enemy_vec).magnitude()

        if distance > 0:
            direction = (player_vec - enemy_vec).normalize()
        else:
            direction = pygame.math.Vector2()

        return (distance, direction)

    def take_damage(self, amount):
        self.health -= amount
        if self.health <= 0:
            self.kill()

    def update(self):
        self.actions()

    def actions(self):
        """Method to be overridden by subclasses."""
        pass

class Enemy3Shooter(Enemy):
    """Enemy 3: Maintains distance and shoots."""
    def __init__(self, pos, groups, player, projectile_group):
        super().__init__(pos, groups, player)
        self.image.fill('blue')
        self.projectile_group = projectile_group
        self.attack_radius = 400
        self.stop_radius = 250
        self.last_shot_time = 0
        self.shoot_cooldown = 1.5 # seconds

    def actions(self):
        distance, direction = self.get_player_distance_direction()

        if distance <= self.attack_radius:
            #
            if distance > self.stop_radius:
                self.direction = direction
                self.rect.center += self.direction * self.speed            # Se estiver na distância ideal, para e atira
            else:
                self.shoot()

    def shoot(self):
        current_time = time.time()
        if current_time - self.last_shot_time >= self.shoot_cooldown:
            # Here you would instantiate the projectile (simplified example)
            print("Enemy 3: Fired projectile!") 
            self.last_shot_time = current_time

class Enemy4Charger(Enemy):
    """Enemy 4: Tank that performs a fast dash."""
    def __init__(self, pos, groups, player):
        super().__init__(pos, groups, player)
        self.image.fill('red')
        self.health = 200 # More health for being a tank
        self.speed = 1
        self.charge_speed = 8
        self.is_charging = False
        self.prepare_start_time = 0
        self.is_preparing = False

    def actions(self):
        distance, direction = self.get_player_distance_direction()

        if not self.is_preparing and not self.is_charging:
            if distance < 300:
                # Starts preparation phase
                self.is_preparing = True
                self.prepare_start_time = time.time()
                self.direction = direction # Locks direction at focus time
            else:
                # Normal slow movement
                self.rect.center += direction * self.speed

        elif self.is_preparing:
            # Stays still for 1 second before advancing
            if time.time() - self.prepare_start_time >= 1.0:
                self.is_preparing = False
                self.is_charging = True
                self.charge_start_time = time.time()

        elif self.is_charging:
            # Fast dash for 0.5 seconds
            self.rect.center += self.direction * self.charge_speed
            if time.time() - self.charge_start_time >= 0.5:
                self.is_charging = False
                # Small cooldown after dash
                self.prepare_start_time = time.time() + 1.0 