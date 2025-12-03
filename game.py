import pygame
import sys
from player import Player
from obstacle import Obstacle
import random
from splash import animated_splash_screen
from particle import Particle




# Initialize Pygame
pygame.init()

# Window settings
WIDTH = 500
HEIGHT = 700
WINDOW = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Color Match")

FONT = pygame.font.SysFont("consolas", 32)

# Colors
BLACK = (0, 0, 0)

# Player color cycle list
PLAYER_COLORS = [
    (255, 0, 0),     # Red
    (0, 255, 0),     # Green
    (0, 0, 255),     # Blue
    (255, 255, 0)    # Yellow
]


def game_over_screen(window, match_score, survival_seconds):
    window.fill((0,0,0))

    big_font = pygame.font.SysFont("consolas", 50)
    small_font = pygame.font.SysFont("consolas", 28)

    text1 = big_font.render("GAME OVER", True, (255, 0, 0))
    text2 = small_font.render(f"Score: {match_score}", True, (255, 255, 255))
    text3 = small_font.render(f"Survived: {survival_seconds:.2f} sec", True, (255, 255, 255))
    text4 = small_font.render("Press ENTER to restart", True, (180,180,180))

    window.blit(text1, (WIDTH//2 - text1.get_width()//2, 200))
    window.blit(text2, (WIDTH//2 - text2.get_width()//2, 300))
    window.blit(text3, (WIDTH//2 - text3.get_width()//2, 350))
    window.blit(text4, (WIDTH//2 - text4.get_width()//2, 420))

    pygame.display.update()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                waiting = False




def main():
    clock = pygame.time.Clock()
    
    particles = []
    
    # Create player
    player = Player(WIDTH // 2, HEIGHT - 80, 20, PLAYER_COLORS)

    obstacles = []
    spawn_timer = 0
    spawn_interval = 1000  
    match_score = 0
    survival_frames = 0

    running = True
    while running:
        dt = clock.tick(60)  
        survival_frames += 1

        #  Handle quit 
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # UPDATE 
        player.update()

        # SPAWN STAR OBSTACLES 
        spawn_timer += dt
        if spawn_timer >= spawn_interval:
            spawn_timer = 0

            # Random sizes
            size = random.choice([20, 30, 45])  

            x = random.randint(size, WIDTH - size)
            y = -size
            color = random.choice(PLAYER_COLORS)
            speed = 3

            obstacles.append(Obstacle(x, y, size, color, speed))


        #  UPDATE OBSTACLES 
        for obs in obstacles[:]:
            obs.update()

            if obs.collides_with(player):

                
                if obs.color == player.color:
                    for _ in range(18):
                        particles.append(Particle(player.x, player.y, player.color))
                        
                    match_score += 1
                    obstacles.remove(obs)

                
                else:
                    survival_seconds = survival_frames / 60
                    game_over_screen(WINDOW, match_score, survival_seconds)
                    return main()   

            if obs.off_screen(HEIGHT):
                obstacles.remove(obs)

            
        #  UPDATE PARTICLES 
        for p in particles[:]:
            p.update()
            if p.is_dead():
                particles.remove(p)

        #  DRAW EVERYTHING
        WINDOW.fill(BLACK)
        
        for p in particles:
            p.draw(WINDOW)

        # Neon glow effect
        glow_color = (
            min(player.color[0] + 80, 255),
            min(player.color[1] + 80, 255),
            min(player.color[2] + 80, 255)
        )
        pygame.draw.circle(WINDOW, glow_color, (player.x, player.y), player.radius + 12)
        pygame.draw.circle(WINDOW, glow_color, (player.x, player.y), player.radius + 6)

        # Player
        player.draw(WINDOW)
        
        # Obstacles
        for obs in obstacles:
            obs.draw(WINDOW)

        
        score_text = FONT.render(f"Score: {match_score}", True, (255, 255, 255))
        WINDOW.blit(score_text, (10, 10))

        pygame.display.update()


if __name__ == "__main__":
    animated_splash_screen(WINDOW, WIDTH, HEIGHT, PLAYER_COLORS)
    main()
