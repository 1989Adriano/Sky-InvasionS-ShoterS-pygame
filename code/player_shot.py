from code.entity import Entity
import code.const as const


class PlayerShot(Entity):
    def __init__(self, name: str, position: tuple):       
        super().__init__(name, position)

    def move(self):
        self.position_x += const.ENTITY_SPEED[self.name]
        self.rect.centerx = int(self.position_x)

    def draw_health(self, window):
        pass
            