import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x, y, radius)

	def draw(self, screen):
                pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

	def update(self, dt):
		self.position = (self.position + self.velocity * dt)

	def split(self):
		self.kill()
		if self.radius <= ASTEROID_MIN_RADIUS:
			return
		else:
			log_event("asteroid_split")
			rand = random.uniform(20, 50)
			newVector1 = self.velocity.rotate(rand)
			newVector2 = self.velocity.rotate(-rand)
			newRadius = self.radius - ASTEROID_MIN_RADIUS
			asteroid1 = Asteroid(self.position.x, self.position.y, newRadius)
			asteroid2 = Asteroid(self.position.x, self.position.y, newRadius)
			asteroid1.velocity = newVector1 * 1.2
			asteroid2.velocity = newVector2 * 1.2
