import pygame
import random
from circleshape import *
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius, velocity):
        super().__init__(x, y, radius)
        self.velocity = velocity

    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 255), self.position, 2)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            old_radius = self.radius
            random_angle = random.uniform(20, 50)
            new_asteroid1 = Asteroid(self.position.x, self.position.y, (old_radius - ASTEROID_MIN_RADIUS), (1.2 * pygame.Vector2(0, 1).rotate(random_angle)))
            new_asteroid2 = Asteroid(self.position.x, self.position.y, (old_radius - ASTEROID_MIN_RADIUS), (1.2 * pygame.Vector2(0, 1).rotate(-random_angle)))
