from code.entity import Entity
from code.const import ENTITY_SPEED, WIN_WIDTH, ENTITY_HEALTH, ENTITY_DAMAGE, ENTITY_SCORE


class PlayerShot(Entity):
    def __init__(self, name: str, position: tuple):       
        super().__init__('Player1Shot', position)
        self.name = name 
        self.health = ENTITY_HEALTH.get(self.name, 1)
        self.damage = ENTITY_DAMAGE.get(self.name, 0)
        self.score = ENTITY_SCORE.get(self.name, 0)

    def move(self):
        self.position_x += ENTITY_SPEED[self.name]
        self.rect.centerx = int(self.position_x)
        if self.rect.left > WIN_WIDTH or self.rect.right < 0:
            self.health = 0
            