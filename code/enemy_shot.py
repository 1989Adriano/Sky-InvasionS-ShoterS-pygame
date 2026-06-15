from code.entity import Entity
import code.const as const


class EnemyShot(Entity):
    def __init__(self, name: str, position: tuple):
        """
        Initializes an EnemyShot entity.
        
        :param name: The name of the enemy shot (e.g., 'Enemy1Shot').
        :param position: The initial (x, y) position of the shot.
        """
        super().__init__(name, position)

    def move(self):
        """
        Moves the enemy shot horizontally across the screen.
        """
        self.position_x -= const.ENTITY_SPEED[self.name]
        self.rect.centerx = int(self.position_x)

    def draw_health(self, window):
        """
        Placeholder method for drawing health. Enemy shots do not display health bars.
        
        :param window: The Pygame surface to draw on (not used here).
        """
        pass
            