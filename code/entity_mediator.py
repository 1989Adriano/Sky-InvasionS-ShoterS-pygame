from code.entity import Entity
from code.enemy import Enemy


class EntityMediator:
    @staticmethod
    def __verify_collision_window(ent: Entity):
        if isinstance(ent, Enemy):
            if ent.rect.right < 0:
                ent_health = ent.health
                ent.health = 0
                ent.health = ent_health
                     

    @staticmethod
    def verify_collision(entity_list: list):
        for i in range(len(entity_list)):
            entity1 = entity_list[i]
            EntityMediator.__verify_collision_window(entity1)

    @staticmethod
    def verify_health(entity_list: list[Entity]):
        for ent in entity_list[::-1]:            
            if hasattr(ent, 'health'):
                if ent.health <= 0:
                    entity_list.remove(ent)


   