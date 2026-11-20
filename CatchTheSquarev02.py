
from pathlib import Path
import pygame
import random

# Initialise Pygame
pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Square")

clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
large_font = pygame.font.Font(None, 60)

# Colours
BACKGROUND = (25, 25, 35)
WHITE = (255, 255, 255)
BLUE = (50, 150, 255)
RED = (255, 70, 70)
GREEN = (50, 200, 100)
YELLOW = (255, 220, 50)

# Game objects
player = pygame.Rect(250, 360, 100, 20)
square = pygame.Rect(random.randint(0, 580), 0, 20, 20)

# Restart button
restart_button = pygame.Rect(200, 230, 200, 50)

# Load high score
HIGH_SCORE_FILE = Path(__file__).resolve().parent / "highscore2.txt"

try:
    high_score = int(HIGH_SCORE_FILE.read_text())
except (FileNotFoundError, ValueError):
    high_score = 0

# Game state
score = 0
lives = 3
game_over = False


def reset_square():
    square.x = random.randint(0, WIDTH - square.width)
    square.y = 0


def reset_game():
    global score, lives, game_over

    score = 0
    lives = 3
    game_over = False

    player.x = 250
    reset_square()


def draw_text(text, font, colour, center):
    """Draw text centred at the specified position."""
    surface = font.render(text, True, colour)
    rectangle = surface.get_rect(center=center)
    screen.blit(surface, rectangle)


# Main game loop
running = True

while running:
    clock.tick(60)

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_r and game_over:
                reset_game()

        # Check restart button clicks
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and game_over:
                if restart_button.collidepoint(event.pos):
                    reset_game()

    # Update game
    if not game_over:

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player.x -= 6

        if keys[pygame.K_RIGHT]:
            player.x += 6

        # Keep paddle within screen
        player.clamp_ip(screen.get_rect())

        # Increase difficulty with score
        speed = 4 + score // 5
        square.y += speed

        # Catch square
        if square.colliderect(player):
            score += 1

            if score > high_score:
                high_score = score
                HIGH_SCORE_FILE.write_text(str(high_score))

            reset_square()

        # Miss square
        elif square.top >= HEIGHT:
            lives -= 1
            reset_square()

            if lives <= 0:
                game_over = True

    # Draw background
    screen.fill(BACKGROUND)

    # Draw paddle and square
    pygame.draw.rect(screen, BLUE, player)
    pygame.draw.rect(screen, RED, square)

    # Scoreboard
    draw_text(f"Score: {score}", font, WHITE, (80, 25))
    draw_text(f"Best: {high_score}", font, YELLOW, (300, 25))
    draw_text(f"Lives: {lives}", font, WHITE, (520, 25))

    # Game Over interface
    if game_over:

        draw_text(
            "GAME OVER",
            large_font,
            RED,
            (WIDTH // 2, 170)
        )

        # Draw restart button
        mouse_pos = pygame.mouse.get_pos()

        if restart_button.collidepoint(mouse_pos):
            button_colour = (70, 230, 120)
        else:
            button_colour = GREEN

        pygame.draw.rect(
            screen,
            button_colour,
            restart_button,
            border_radius=10
        )

        draw_text(
            "RESTART",
            font,
            WHITE,
            restart_button.center
        )

        draw_text(
            "Press R to restart | Esc to quit",
            pygame.font.Font(None, 24),
            WHITE,
            (WIDTH // 2, 310)
        )

    pygame.display.flip()

pygame.quit()
