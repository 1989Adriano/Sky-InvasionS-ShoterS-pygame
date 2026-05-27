from code.entity import Entity
from code.const import ENTITY_SPEED, WIN_WIDTH


class EnemyShot(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)

    def move(self, ):
        self.position_x -= ENTITY_SPEED[self.name]
        self.rect.centerx = int(self.position_x)
        if self.rect.left > WIN_WIDTH:
            self.health = 0
            