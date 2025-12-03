import pygame
import math

class Obstacle:
    def __init__(self, x, y, size, color, speed):
        self.x = x
        self.y = y
        self.size = size  
        self.color = color
        self.speed = speed

    def update(self):
        self.y += self.speed

    def off_screen(self, height):
        return self.y - self.size > height

    def collides_with(self, player):
        
        dist_x = abs(player.x - self.x)
        dist_y = abs(player.y - self.y)

        if dist_x > (self.size + player.radius): return False
        if dist_y > (self.size + player.radius): return False
        return True

    def draw(self, surface):
        points = []
        outer = self.size
        inner = self.size 

        # Create 5-point star
        for i in range(10):
            angle = i * (math.pi / 5)
            radius = outer if i % 2 == 0 else inner
            px = self.x + radius * math.sin(angle)
            py = self.y + radius * math.cos(angle)
            points.append((px, py))

        pygame.draw.polygon(surface, self.color, points)
