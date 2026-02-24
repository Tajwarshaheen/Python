import pygame
import random

pygame.init()

# Screen settings
WIDTH = 600
HEIGHT = 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch The Box")

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

# Player settings
player_size = 50
player_x = WIDTH // 2
player_y = HEIGHT // 2
speed = 5

# Target box
target_size = 30
target_x = random.randint(0, WIDTH - target_size)
target_y = random.randint(0, HEIGHT - target_size)

# Score
score = 0
font = pygame.font.SysFont(None, 35)

clock = pygame.time.Clock()
running = True

while running:
    clock.tick(60)
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
          

    # Key controls
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_x -= speed
    if keys[pygame.K_RIGHT]:
        player_x += speed
    if keys[pygame.K_UP]:
        player_y -= speed
    if keys[pygame.K_DOWN]:
        player_y += speed

    # Draw player
    player = pygame.draw.rect(screen, GREEN, (player_x, player_y, player_size, player_size))

    # Draw target
    target = pygame.draw.rect(screen, RED, (target_x, target_y, target_size, target_size))

    # Collision detection
    if player.colliderect(target):
        score += 1
        target_x = random.randint(0, WIDTH - target_size)
        target_y = random.randint(0, HEIGHT - target_size)

    # Show score
    score_text = font.render("Score: " + str(score), True, (0, 0, 0))
    screen.blit(score_text, (10, 10))

    pygame.display.update()

pygame.quit()
