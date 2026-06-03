import code.const as const
from code.background import Background
from code.enemy import Enemy
from code.enemy_shot import EnemyShot
from code.entity import Entity
from code.player import Player
from code.player_shot import PlayerShot


class EntityMediator:
    @staticmethod
    def __verify_collision_window(ent: Entity):
        if isinstance(ent, Enemy):
            if ent.rect.right < 0:
                ent.health = 0

        if isinstance(ent, PlayerShot):
            if ent.rect.left >= const.WIN_WIDTH:
                ent.health = 0

        if isinstance(ent, EnemyShot):
            if ent.rect.right < 0:
                ent.health = 0

    @staticmethod
    def __verify_collision_entity(ent1, ent2):
        valid_collision = False

        # Collision between: Enemy (incl. subclasses like Boss) vs PlayerShot | Player vs EnemyShot | Player vs Enemy
        # Using isinstance to correctly detect subclasses like Enemy8
        if (isinstance(ent1, Enemy) and isinstance(ent2, PlayerShot)) or (isinstance(ent2, Enemy) and isinstance(ent1, PlayerShot)) or \
           (isinstance(ent1, Player) and isinstance(ent2, EnemyShot)) or (isinstance(ent2, Player) and isinstance(ent1, EnemyShot)) or \
           (isinstance(ent1, Player) and isinstance(ent2, Enemy)) or (isinstance(ent2, Player) and isinstance(ent1, Enemy)):
            valid_collision = True

        # Interaction validation
        if  valid_collision:
            # Optimized collision check using Pygame's colliderect
            if ent1.rect.colliderect(ent2.rect):
                ent1.health -= ent2.damage
                ent2.health -= ent1.damage
                ent1.last_dmg = ent2.name
                ent2.last_dmg = ent1.name

    @staticmethod
    def __give_score(enemy: Enemy, entity_list: list[Entity]):
        if enemy.last_dmg == 'Player1Shot':
            for ent in entity_list:
                if ent.name == 'Player1':
                    ent.score += enemy.score
        elif enemy.last_dmg == 'Player2Shot':
            for ent in entity_list:
                if ent.name == 'Player2':
                    ent.score += enemy.score
       
    @staticmethod
    def verify_collision(entity_list: list):
        for i in range(len(entity_list)):
            entity1 = entity_list[i]
            EntityMediator.__verify_collision_window(entity1)
            for j in range(i + 1, len(entity_list)):
                entity2 = entity_list[j]
                EntityMediator.__verify_collision_entity(entity1, entity2)

    @staticmethod
    def verify_health(entity_list: list[Entity]):
        for ent in entity_list[::-1]:
            if isinstance(ent, Background):
                continue

            if ent.health <= 0:
                if isinstance(ent, Enemy):
                    EntityMediator.__give_score(ent, entity_list)
                entity_list.remove(ent)
