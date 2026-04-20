from circleshape import CircleShape
import pygame, random
from constants import *
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.color = "white"

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            velocity1 = self.velocity.rotate(angle)
            velocity2 = self.velocity.rotate(-angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid1.velocity = velocity1 * 1.2
            asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid2.velocity = velocity2 * 1.2

    def bounce(self, other):
        log_event("asteroid_bounce")
        
        # Calculate direction away from the other asteroid
        collision_vector = self.position - other.position
        distance = collision_vector.length()
        
        if distance == 0:
            return
        
        # Normalize to get the direction
        direction = collision_vector / distance
        
        # Preserve current speed but change direction to move away
        current_speed = self.velocity.length()
        self.velocity = direction * current_speed
        self.color = "red"




        
            