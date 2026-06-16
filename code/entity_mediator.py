import code.const as const
from typing import List
from code.background import Background
from code.enemy import Enemy
from code.enemy_shot import EnemyShot
from code.entity import Entity
from code.player import Player
from code.player_shot import PlayerShot


class EntityMediator:
    """Handles collision logic and inter-entity interactions."""

    @staticmethod
    def __verify_collision_window(ent: Entity) -> None:
        """
        Checks if an entity has left the screen boundaries and, if so,
        sets its health to 0 to mark it for removal.
        
        :param ent: The Entity object to check.
        """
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
    def __verify_collision_entity(ent1: Entity, ent2: Entity) -> None:
        """
        Handles collision detection and damage calculation between two entities.
        Only specific types of collisions (e.g., Player vs Enemy, Shot vs Enemy) are processed.
        
        :param ent1: The first Entity object.
        :param ent2: The second Entity object.
        """
        valid_collision = False

        # Collision between: Enemy (incl. subclasses like Boss) vs PlayerShot | Player vs EnemyShot | Player vs Enemy
        # Using isinstance to correctly detect subclasses like Enemy8
        if (isinstance(ent1, Enemy) and isinstance(ent2, PlayerShot)) or (isinstance(ent2, Enemy) and isinstance(ent1, PlayerShot)) or \
           (isinstance(ent1, Player) and isinstance(ent2, EnemyShot)) or (isinstance(ent2, Player) and isinstance(ent1, EnemyShot)) or \
           (isinstance(ent1, Player) and isinstance(ent2, Enemy)) or (isinstance(ent2, Player) and isinstance(ent1, Enemy)):
            valid_collision = True

        # Interaction validation
        if valid_collision:
            # Optimized collision check using Pygame's colliderect
            if ent1.rect.colliderect(ent2.rect):
                ent1.health -= ent2.damage
                ent2.health -= ent1.damage
                ent1.last_dmg = ent2.name
                ent2.last_dmg = ent1.name

    @staticmethod
    def __give_score(enemy: Enemy, entity_list: List[Entity]) -> None: # type: ignore
        """
        Awards score to the player who dealt the final blow to an enemy.
        
        :param enemy: The Enemy entity that was destroyed.
        :param entity_list: The current list of all active entities in the game.
        """
        if enemy.last_dmg == 'Player1Shot':
            for ent in entity_list:
                if ent.name == 'Player1':
                    ent.score += enemy.score
        elif enemy.last_dmg == 'Player2Shot':
            for ent in entity_list:
                if ent.name == 'Player2':
                    ent.score += enemy.score
       
    @staticmethod
    def verify_collision(entity_list: List[Entity]) -> None: # type: ignore
        """
        Iterates through all entities to check for collisions:
        1. Against window boundaries (e.g., shots leaving the screen).
        2. Between pairs of entities (e.g., player shot hitting an enemy).
        
        :param entity_list: The current list of all active entities in the game.
        """
        for i in range(len(entity_list)):
            entity1 = entity_list[i]
            EntityMediator.__verify_collision_window(entity1)
            for j in range(i + 1, len(entity_list)):
                entity2 = entity_list[j]
                EntityMediator.__verify_collision_entity(entity1, entity2)

    @staticmethod
    def verify_health(entity_list: List[Entity]) -> None: # type: ignore
        """
        Removes entities with health less than or equal to 0 from the list.
        If the removed entity is an Enemy, it triggers score awarding to the player.
        
        :param entity_list: The current list of all active entities in the game.
        """
        for ent in entity_list[::-1]:
            if isinstance(ent, Background):
                continue

            if ent.health <= 0:
                if isinstance(ent, Enemy):
                    EntityMediator.__give_score(ent, entity_list)
                entity_list.remove(ent)
