import pygame

class Player:
    def __init__(self, x, y, radius, colors):
        self.x = x
        self.y = y
        self.radius = radius

        # List of colors the player cycles through
        self.colors = colors
        self.color_index = 0
        self.color = self.colors[self.color_index]

        # Movement speed
        self.speed = 8

        # Timer for automatic color switching
        self.color_switch_time = 4000  
        self.last_color_switch = pygame.time.get_ticks()

    def update(self):
        keys = pygame.key.get_pressed()

        # Move left
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= self.speed

        # Move right
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed

        # Keep player inside screen
        if self.x - self.radius < 0:
            self.x = self.radius
        if self.x + self.radius > 500:
            self.x = 500 - self.radius

        # Auto color switch
        now = pygame.time.get_ticks()
        if now - self.last_color_switch >= self.color_switch_time:
            self.color_index = (self.color_index + 1) % len(self.colors)
            self.color = self.colors[self.color_index]
            self.last_color_switch = now

    def draw(self, window):
        pygame.draw.circle(window, self.color, (self.x, self.y), self.radius)
