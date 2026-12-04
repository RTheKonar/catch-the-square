from pathlib import Path
import random
import pygame

pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Square - Four Levels")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
small_font = pygame.font.Font(None, 26)
large_font = pygame.font.Font(None, 58)

# Colours
BACKGROUND = (25, 25, 35)
WHITE = (255, 255, 255)
BLUE = (50, 150, 255)
RED = (255, 70, 70)
YELLOW = (255, 220, 50)
GREEN = (50, 200, 100)
HOVER_GREEN = (70, 230, 120)
DARK_BUTTON = (55, 65, 85)

# Level configuration: higher difficulty means fewer yellow power-ups.
LEVELS = (
    ("Easy", 0.50),
    ("Normal", 0.25),
    ("Hard", 0.10),
    ("HardCore", 0.04),
)
YELLOW_SPAWN_CHANCE = LEVELS[2][1]  # Updated when a level is chosen.
current_level = None
menu_active = True
level_buttons = [pygame.Rect(135, 141 + i * 51, 330, 42) for i in range(4)]

# Red square and paddle settings
INITIAL_PADDLE_WIDTH = 160
MIN_PADDLE_WIDTH = 60
MAX_PADDLE_WIDTH = 220
WIDTH_DECREASE = 20
SHRINK_INTERVAL = 15
INITIAL_PADDLE_SPEED = 6
MAX_PADDLE_SPEED = 14
INITIAL_FALL_SPEED = 2.5
SPEED_INCREMENT = 0.06

# Yellow square settings
YELLOW_UNLOCK_SCORE = 20
YELLOW_FALL_SPEED = 2.5
YELLOW_HORIZONTAL_SPEED = 2.0

player = pygame.Rect(0, 360, INITIAL_PADDLE_WIDTH, 20)
player.centerx = WIDTH // 2
square = pygame.Rect(random.randint(0, WIDTH - 20), 0, 20, 20)
square_y = float(square.y)  # Keep fractional position for smooth movement.

yellow = pygame.Rect(0, 0, 20, 20)
yellow_active = False
yellow_x = 0.0
yellow_y = 0.0
yellow_dx = 0.0
yellow_turned = False

# Buttons shown during play or after Game Over.
reset_button = pygame.Rect(470, 60, 115, 35)
change_level_button = pygame.Rect(15, 60, 120, 35)
restart_button = pygame.Rect(200, 230, 200, 50)

# High-score directory.
HIGH_SCORE_DIR = Path(__file__).resolve().parent

HIGH_SCORE_FILE = None
high_score = 0

score = 0
lives = 3
game_over = False
width_bonus = 0
player_speed = INITIAL_PADDLE_SPEED
upgrade_message = ""
upgrade_message_until = 0


def draw_text(message, text_font, colour, centre):
    surface = text_font.render(message, True, colour)
    screen.blit(surface, surface.get_rect(center=centre))


def draw_button(rect, message, text_font=small_font):
    colour = HOVER_GREEN if rect.collidepoint(pygame.mouse.get_pos()) else GREEN
    pygame.draw.rect(screen, colour, rect, border_radius=8)
    draw_text(message, text_font, WHITE, rect.center)


def reset_square():
    global square_y
    square.x = random.randint(0, WIDTH - square.width)
    square_y = 0.0
    square.y = 0


def update_paddle_width():
    base_width = max(
        MIN_PADDLE_WIDTH,
        INITIAL_PADDLE_WIDTH - (score // SHRINK_INTERVAL) * WIDTH_DECREASE,
    )
    new_width = min(MAX_PADDLE_WIDTH, base_width + width_bonus)
    old_centre = player.centerx
    player.width = new_width
    player.centerx = old_centre
    player.clamp_ip(screen.get_rect())


def reset_game():
    """Start a fresh game at the currently selected level."""
    global score, lives, game_over, width_bonus, player_speed
    global yellow_active, upgrade_message, upgrade_message_until
    score = 0
    lives = 3
    game_over = False
    width_bonus = 0
    player_speed = INITIAL_PADDLE_SPEED
    yellow_active = False
    upgrade_message = ""
    upgrade_message_until = 0
    player.width = INITIAL_PADDLE_WIDTH
    player.centerx = WIDTH // 2
    reset_square()


def choose_level(index):
    global current_level, YELLOW_SPAWN_CHANCE, menu_active
    global HIGH_SCORE_FILE, high_score

    current_level, YELLOW_SPAWN_CHANCE = LEVELS[index]

    # Choose the high-score file for this level
    HIGH_SCORE_FILE = (
        HIGH_SCORE_DIR
        / f"highscore_{current_level.lower()}.txt"
    )

    # Load the corresponding high score
    try:
        high_score = int(HIGH_SCORE_FILE.read_text())
    except (FileNotFoundError, ValueError):
        high_score = 0

    reset_game()
    menu_active = False


def spawn_yellow():
    global yellow_active, yellow_x, yellow_y, yellow_dx, yellow_turned
    if (
        score >= YELLOW_UNLOCK_SCORE
        and not yellow_active
        and random.random() < YELLOW_SPAWN_CHANCE
    ):
        yellow_active = True
        yellow_x = float(random.randint(0, WIDTH - yellow.width))
        yellow_y = 0.0
        yellow_dx = random.choice((-1, 1)) * YELLOW_HORIZONTAL_SPEED
        yellow_turned = False
        yellow.topleft = (int(yellow_x), int(yellow_y))


def apply_yellow_upgrade():
    global lives, width_bonus, player_speed
    global upgrade_message, upgrade_message_until

    choices = ["life"]
    if player.width < MAX_PADDLE_WIDTH:
        choices.append("width")
    if player_speed < MAX_PADDLE_SPEED:
        choices.append("speed")

    upgrade = random.choice(choices)
    if upgrade == "life":
        lives += 1
        upgrade_message = "BONUS: +1 LIFE!"
    elif upgrade == "width":
        width_bonus += 20
        update_paddle_width()
        upgrade_message = "BONUS: WIDER PADDLE!"
    else:
        player_speed += 1
        upgrade_message = "BONUS: FASTER PADDLE!"

    upgrade_message_until = pygame.time.get_ticks() + 1800


running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif menu_active:
                keys_to_levels = {
                    pygame.K_1: 0,
                    pygame.K_2: 1,
                    pygame.K_3: 2,
                    pygame.K_4: 3,
                }
                if event.key in keys_to_levels:
                    choose_level(keys_to_levels[event.key])
            elif event.key == pygame.K_r:
                reset_game()  # Restart current level at any time.
            elif event.key == pygame.K_l:
                menu_active = True  # Return to level selection.

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if menu_active:
                for i, button in enumerate(level_buttons):
                    if button.collidepoint(event.pos):
                        choose_level(i)
                        break
            elif change_level_button.collidepoint(event.pos):
                menu_active = True
            elif reset_button.collidepoint(event.pos):
                reset_game()
            elif game_over and restart_button.collidepoint(event.pos):
                reset_game()

    if not menu_active and not game_over:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.x -= player_speed
        if keys[pygame.K_RIGHT]:
            player.x += player_speed
        player.clamp_ip(screen.get_rect())

        # Red square: slowly accelerate at each point.
        speed = INITIAL_FALL_SPEED + score * SPEED_INCREMENT
        square_y += speed
        square.y = int(square_y)

        if square.colliderect(player):
            score += 1
            update_paddle_width()
            if score > high_score:
                high_score = score
                HIGH_SCORE_FILE.write_text(str(high_score))
            reset_square()  # Every catch resets, not only new records!
            spawn_yellow()
        elif square.top >= HEIGHT:
            lives -= 1
            reset_square()
            if lives <= 0:
                game_over = True
                yellow_active = False
            else:
                spawn_yellow()

        # Yellow square movement is independent of the red-square logic.
        if yellow_active and not game_over:
            yellow_y += YELLOW_FALL_SPEED
            yellow_x += yellow_dx

            if yellow_x <= 0:
                yellow_x = 0.0
                yellow_dx = abs(yellow_dx)
            elif yellow_x >= WIDTH - yellow.width:
                yellow_x = float(WIDTH - yellow.width)
                yellow_dx = -abs(yellow_dx)

            if yellow_y >= HEIGHT / 2 and not yellow_turned:
                yellow_dx = -yellow_dx
                yellow_turned = True

            yellow.topleft = (int(yellow_x), int(yellow_y))
            if yellow.colliderect(player):
                yellow_active = False
                apply_yellow_upgrade()
            elif yellow.top >= HEIGHT:
                yellow_active = False  # Missing yellow costs no lives.

    screen.fill(BACKGROUND)

    if menu_active:
        draw_text("CATCH THE SQUARE", large_font, WHITE, (WIDTH // 2, 65))
        draw_text("Choose your level", font, YELLOW, (WIDTH // 2, 116))
        for i, button in enumerate(level_buttons):
            name, chance = LEVELS[i]
            draw_button(button, f"{i + 1}. {name}")
        draw_text("Click a level or press 1-4  |  Esc: Quit", small_font,
                  WHITE, (WIDTH // 2, 374))
    else:
        pygame.draw.rect(screen, BLUE, player)
        pygame.draw.rect(screen, RED, square)
        if yellow_active and not game_over:
            pygame.draw.rect(screen, YELLOW, yellow)

        draw_text(f"Score: {score}", font, WHITE, (80, 25))
        draw_text(f"Best: {high_score}", font, YELLOW, (300, 25))
        draw_text(f"Lives: {lives}", font, WHITE, (520, 25))
        draw_button(change_level_button, "LEVELS")
        draw_button(reset_button, "RESET")
        draw_text(f"{current_level}",
                  small_font, WHITE, (WIDTH // 2, 77))

        if not game_over and pygame.time.get_ticks() < upgrade_message_until:
            draw_text(upgrade_message, small_font, YELLOW, (WIDTH // 2, 113))

        if game_over:
            draw_text("GAME OVER", large_font, RED, (WIDTH // 2, 170))
            draw_button(restart_button, "RESTART", font)
            draw_text("R: Restart  |  L: Levels  |  Esc: Quit", small_font,
                      WHITE, (WIDTH // 2, 315))

    pygame.display.flip()

pygame.quit()
