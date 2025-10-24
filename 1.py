import pygame
import sys
import random
import time

# Initialize Pygame
pygame.init()

# Window size
WIDTH, HEIGHT = 1000, 700
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tank Battle Game")

# Colors
WHITE = (255, 255, 255)
RED = (250, 0, 0)
BLUE = (0, 0, 250)
BLACK = (0, 0, 0)

# Load tank image
tank_img = pygame.image.load("tank.png")
tank_img = pygame.transform.scale(tank_img, (50, 50))
tank_img_flipped = pygame.transform.flip(tank_img, True, False)

# Player tanks
tank1 = pygame.Rect(100, HEIGHT // 3, 50, 50)
tank2 = pygame.Rect(850, HEIGHT // 3, 50, 50)
hp1 = 100
hp2 = 100

# Bullets
bullets1 = []
bullets2 = []
bullet_speed = 10
max_bullets = 8
reload_time = 4000
last_shot1 = 0
last_shot2 = 0
reloading1 = False
reloading2 = False

# Obstacles (Inside center square)
obstacles = [pygame.Rect(WIDTH//2 - 100 + i*50, HEIGHT//2 - 100 + j*50, 40, 40) for i in range(4) for j in range(4)]

# Speed
speed = 5

# Font
font = pygame.font.SysFont(None, 36)

# Clock
clock = pygame.time.Clock()

# Rounds
rounds = 0
max_rounds = 3

def draw(hp1, hp2):
    win.fill(WHITE)

    # Health bars
    pygame.draw.rect(win, RED, (50, 30, hp1 * 2, 20))
    pygame.draw.rect(win, BLUE, (WIDTH - 250, 30, hp2 * 2, 20))

    # Obstacles
    for obs in obstacles:
        pygame.draw.rect(win, BLACK, obs)

    # Tanks
    win.blit(tank_img, (tank1.x, tank1.y))
    win.blit(tank_img_flipped, (tank2.x, tank2.y))

    # Bullets
    for b in bullets1:
        pygame.draw.circle(win, BLACK, (b.x, b.y), 5)
    for b in bullets2:
        pygame.draw.circle(win, BLACK, (b.x, b.y), 5)

    pygame.display.update()

def move_tank(tank, keys, up, down, left, right):
    original = tank.copy()
    if keys[up]:
        tank.y -= speed
    if keys[down]:
        tank.y += speed
    if keys[left]:
        tank.x -= speed
    if keys[right]:
        tank.x += speed
    # Collision with obstacles
    for obs in obstacles:
        if tank.colliderect(obs):
            tank.x, tank.y = original.x, original.y

while True:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()

    # Movement
    move_tank(tank1, keys, pygame.K_w, pygame.K_s, pygame.K_a, pygame.K_d)
    move_tank(tank2, keys, pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT)

    # Shooting
    current_time = pygame.time.get_ticks()

    if keys[pygame.K_SPACE] and not reloading1:
        if len(bullets1) < max_bullets:
            bullets1.append(pygame.Rect(tank1.centerx, tank1.centery, 10, 5))
        elif not reloading1:
            reloading1 = True
            last_shot1 = current_time

    if keys[pygame.K_RCTRL] and not reloading2:
        if len(bullets2) < max_bullets:
            bullets2.append(pygame.Rect(tank2.centerx, tank2.centery, 10, 5))
        elif not reloading2:
            reloading2 = True
            last_shot2 = current_time

    if reloading1 and current_time - last_shot1 >= reload_time:
        bullets1.clear()
        reloading1 = False

    if reloading2 and current_time - last_shot2 >= reload_time:
        bullets2.clear()
        reloading2 = False

    # Bullet movement
    for b in bullets1[:]:
        b.x += bullet_speed
        if b.colliderect(tank2):
            bullets1.remove(b)
            hp2 -= 15
        elif any(b.colliderect(obs) for obs in obstacles):
            bullets1.remove(b)
        elif b.x > WIDTH:
            bullets1.remove(b)

    for b in bullets2[:]:
        b.x -= bullet_speed
        if b.colliderect(tank1):
            bullets2.remove(b)
            hp1 -= 15
        elif any(b.colliderect(obs) for obs in obstacles):
            bullets2.remove(b)
        elif b.x < 0:
            bullets2.remove(b)

    # Win condition
    if hp1 <= 0 or hp2 <= 0:
        win.fill(WHITE)
        msg = "Player 2 Wins Round!" if hp1 <= 0 else "Player 1 Wins Round!"
        text = font.render(msg, True, BLACK)
        win.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2))
        pygame.display.update()
        pygame.time.delay(3000)

        rounds += 1
        if rounds == max_rounds:
            final_msg = "Game Over! Player 2 Wins the Match!" if hp1 <= 0 else "Game Over! Player 1 Wins the Match!"
            win.fill(WHITE)
            final_text = font.render(final_msg, True, BLACK)
            win.blit(final_text, (WIDTH // 2 - final_text.get_width() // 2, HEIGHT // 2))
            pygame.display.update()
            pygame.time.delay(4000)
            pygame.quit()
            sys.exit()

        # Reset for next round
        tank1.topleft = (100, HEIGHT // 2)
        tank2.topleft = (850, HEIGHT // 2)
        hp1 = 100
        hp2 = 100
        bullets1.clear()
        bullets2.clear()
        reloading1 = False
        reloading2 = False

    draw(hp1, hp2)
