import pygame
import random
from constants import *
from circleshape import CircleShape
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity*dt
          
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS: return
        log_event("asteroid_split")
        random_angle = random.uniform(20, 50)
        new_vector = self.velocity.rotate(random_angle)
        other_new_vector = self.velocity.rotate(-random_angle)
        split_asteroid_one = Asteroid(
            self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS
            )
        split_asteroid_two = Asteroid(
            self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS
            )
        split_asteroid_one.velocity = new_vector * 1.2
        split_asteroid_two.velocity = other_new_vector * 1.2

