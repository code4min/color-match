import pygame
import random
import math

class Particle:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y

        # Random direction
        angle = random.uniform(0, math.pi * 2)
        speed = random.uniform(2, 5)

        self.vel_x = math.cos(angle) * speed
        self.vel_y = math.sin(angle) * speed

        self.color = color
        self.radius = random.randint(3, 6)
        self.life = 25  

    def update(self):
        self.x += self.vel_x
        self.y += self.vel_y
        self.life -= 1
        
        # Slow down particles
        self.vel_x *= 0.9
        self.vel_y *= 0.9

    def draw(self, window):
        if self.life > 0:
            alpha = max(0, int((self.life / 25) * 255))
            surf = pygame.Surface((self.radius*2, self.radius*2), pygame.SRCALPHA)
            pygame.draw.circle(surf, (*self.color, alpha), (self.radius, self.radius), self.radius)
            window.blit(surf, (self.x - self.radius, self.y - self.radius))

    def is_dead(self):
        return self.life <= 0
