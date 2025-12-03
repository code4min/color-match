import pygame
import random
import math

def animated_splash_screen(window, width, height, player_colors):
    clock = pygame.time.Clock()
    title_font = pygame.font.SysFont("consolas", 60, bold=True)
    small_font = pygame.font.SysFont("consolas", 28)

    # Player circle glow animation variables
    glow_radius = 30
    pulse = 0
    pulse_direction = 1

    # Falling star for background effect
    star_x = random.randint(50, width - 50)
    star_y = -40
    star_speed = 5
    star_color = random.choice(player_colors)

    running = True
    while running:
        clock.tick(60)
        window.fill((10, 10, 10))

        # Animate glow pulse
        pulse += 0.05 * pulse_direction
        if pulse > 2 or pulse < -2:
            pulse_direction *= -1

        # Draw pulsing circle
        player_color = random.choice(player_colors)
        glow = (min(player_color[0] + 100, 255),
                min(player_color[1] + 100, 255),
                min(player_color[2] + 100, 255))

        pygame.draw.circle(window, glow,
                           (width // 2, height // 2 + 80),
                           glow_radius + pulse * 4)

        pygame.draw.circle(window, player_color,
                           (width // 2, height // 2 + 80),
                           30)

        # Draw falling star
        pygame.draw.polygon(window, star_color, _star_points(star_x, star_y, 25))
        star_y += star_speed
        if star_y > height + 40:
            star_y = -40
            star_x = random.randint(50, width - 50)
            star_color = random.choice(player_colors)

        # Title text
        title = title_font.render("COLOR MATCH", True, (255, 255, 255))
        title2 = title_font.render("DODGE", True, (255, 255, 255))
        press = small_font.render("Press ENTER to Start", True, (200, 200, 200))

        window.blit(title, (width//2 - title.get_width()//2, 120))
        window.blit(title2, (width//2 - title2.get_width()//2, 180))
        window.blit(press, (width//2 - press.get_width()//2, 480))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    running = False  # Continue to game


def _star_points(x, y, size):
    """Generate star polygon points for splash star."""
    points = []
    outer = size
    inner = size // 2
    for i in range(10):
        angle = i * (math.pi / 5)
        radius = outer if i % 2 == 0 else inner
        px = x + radius * math.sin(angle)
        py = y + radius * math.cos(angle)
        points.append((px, py))
    return points
