from circleshape import *
from constants import SHOT_RADIUS, PLAYER_SHOOT_SPEED, PLAYER_TURN_SPEED

class Shot(CircleShape):
    def __init__(self, x, y, radius, rotation):
        super().__init__(x, y, radius)
        self.velocity = pygame.Vector2(0, 1).rotate(rotation)
        # self.position += pygame.Vector2.rotate(rotation)

    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 255), self.position, SHOT_RADIUS)

    def update(self, dt):
        self.position += (self.velocity * PLAYER_SHOOT_SPEED * dt) 

