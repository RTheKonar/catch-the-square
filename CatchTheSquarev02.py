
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
#player = pygame.Rect(250, 360, 100, 20)
INITIAL_PADDLE_WIDTH = 160
MIN_PADDLE_WIDTH = 60
WIDTH_DECREASE = 20
SHRINK_INTERVAL=15
player = pygame.Rect(0,360, INITIAL_PADDLE_WIDTH, 20)
player.centerx = WIDTH // 2
square = pygame.Rect(random.randint(0, 580), 0, 20, 20)
yellow = pygame.Rect(0,0,20,20)
yellow_active=False
yellow_x = 0.0
yellow_y = 0.0
yellow_dx = 0.0
yellow_turned = False
upgrade_message = ""   
upgrade_message_until = 0
YELLOW_UNLOCK_SCORE = 20
YELLOW_SPAWN_CHANCE = 0.04
YELLOW_FALL_SPEED = 2.5
YELLOW_HORIZONTAL_SPEED = 2.0

#Power-up settings
width_bonus = 0
player_speed = 6

MAX_PLAYER_SPEED = 14
MAX_PADDLE_WIDTH = 220
square_y = float(square.y) #use float for smooth movement
INITIAL_FALL_SPEED = 2.5
SPEED_INCREMENT = 0.06
# Restart button
restart_button = pygame.Rect(200, 230, 200, 50)
reset_button = pygame.Rect(470,60,115,35)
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

def spawn_yellow():
    global yellow_active, yellow_x, yellow_y, yellow_dx, yellow_turned

    if (score >= YELLOW_UNLOCK_SCORE and not yellow_active and random.random() < YELLOW_SPAWN_CHANCE):
        yellow_active = True
        yellow_x = float(random.randint(0, WIDTH - yellow.width))
        yellow_y = 0.0
        yellow_dx = float(random.choice([-YELLOW_HORIZONTAL_SPEED, YELLOW_HORIZONTAL_SPEED]))
        yellow_turned = False
        yellow.topleft = (int(yellow_x), int(yellow_y))

def reset_square():
    global square_y
    square.x = random.randint(0, WIDTH - square.width)
    square_y = 0.0
    square.y = 0

def update_paddle_width():
    base_width = max(MIN_PADDLE_WIDTH,INITIAL_PADDLE_WIDTH - (score//SHRINK_INTERVAL)*WIDTH_DECREASE)

    new_width = min(base_width + width_bonus, MAX_PADDLE_WIDTH)
    old_center = player.centerx
    player.width = new_width
    player.centerx = old_center
    player.clamp_ip(screen.get_rect())

def apply_yellow_upgrade():
    global lives,width_bonus,player_speed,upgrade_message,upgrade_message_until
    choices = ["life"]
    if player.width < MAX_PADDLE_WIDTH:
        choices.append("width")
    if player_speed < MAX_PLAYER_SPEED:
        choices.append("speed")
    upgrade = random.choice(choices)
    if upgrade == "life":
        lives += 1
        upgrade_message = "BONUS: +1 LIFE!"
    elif upgrade == "width":
        width_bonus += 20
        update_paddle_width()
        upgrade_message = "BONUS: WIDER PADDLE!"

    elif upgrade == "speed":
        player_speed += 1
        upgrade_message = "BONUS: FASTER PADDLE!"
    upgrade_message_until = pygame.time.get_ticks() + 1800  # Show message 
def reset_game():
    global score, lives, game_over, width_bonus, player_speed, yellow_active, upgrade_message, upgrade_message_until

    score = 0
    lives = 3
    game_over = False

    #reset power-ups
    width_bonus = 0
    player_speed = player_speed
    yellow_active = False

    upgrade_message = " " 
    upgrade_message_until = 0

    update_paddle_width()
    player.centerx = WIDTH//2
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

            if event.key == pygame.K_r:
                reset_game()

        # Check restart button clicks
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if game_over:
                    if restart_button.collidepoint(event.pos):
                        reset_game()
                    else:

                        if reset_button.collidepoint(event.pos):
                            reset_game()

    # Update game
    if not game_over:

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player.x -= player_speed

        if keys[pygame.K_RIGHT]:
            player.x += player_speed

        # Keep paddle within screen
        player.clamp_ip(screen.get_rect())

        # Increase difficulty with score
        speed = INITIAL_FALL_SPEED + (score * SPEED_INCREMENT)
        square_y += speed
        #Update rectangle for rendering and collision detection
        square.y = int(square_y)
        # Catch red square
        if square.colliderect(player):
            score += 1
            update_paddle_width()
            if score>high_score:
                high_score=score
                HIGH_SCORE_FILE.write_text(str(high_score))
                
            reset_square()
            spawn_yellow()
        

        #Miss red square
        elif square.top >= HEIGHT:
            lives -= 1
            reset_square()

            if lives <= 0:
                game_over = True
            else:
                spawn_yellow()
            #new_width = max(MIN_PADDLE_WIDTH,INITIAL_PADDLE_WIDTH - (score//SHRINK_INTERVAL)*(WIDTH_DECREASE))

            #if new_width!=player.width:
                #old_center=player.centerx
                #player.width = new_width
                #player.centerx = old_center

            #if score > high_score:
                #high_score = score
                #HIGH_SCORE_FILE.write_text(str(high_score))
            #player.clamp_ip(screen.get_rect())
            #reset_square()

        if yellow_active and not game_over:
                    yellow_y += YELLOW_FALL_SPEED
                    yellow_x += yellow_dx
        
                    # Bounce off walls
                    if yellow_x <= 0 :
                        yellow_x = 0
                        yellow_dx = abs(yellow_dx)
                    elif yellow_x >= WIDTH - yellow.width:
                        yellow_x = WIDTH - yellow.width
                        yellow_dx = -abs(yellow_dx)
                    if yellow_y >= HEIGHT/2 and not yellow_turned:
                        yellow_dx = -yellow_dx
                        yellow_turned = True
                    
        
                    # Update rectangle for rendering and collision detection
                    yellow.topleft = (int(yellow_x), int(yellow_y))
        
                    # Check for collision with paddle
                    if yellow.colliderect(player):
                        
                        yellow_active = False
                        apply_yellow_upgrade()
                    # Check if yellow square goes off screen
                    elif yellow.top >= HEIGHT:
                        yellow_active = False
       

    # Draw background
    screen.fill(BACKGROUND)

    # Draw paddle and square
    pygame.draw.rect(screen, BLUE, player)
    pygame.draw.rect(screen, RED, square)
    if yellow_active and not game_over:
        pygame.draw.rect(screen,YELLOW,yellow)

    # Scoreboard
    draw_text(f"Score: {score}", font, WHITE, (80, 25))
    draw_text(f"Best: {high_score}", font, YELLOW, (300, 25))
    draw_text(f"Lives: {lives}", font, WHITE, (520, 25))
    if not game_over:
        mouse_pos = pygame.mouse.get_pos()
        if reset_button.collidepoint(mouse_pos):
            button_colour = (70,230,120)
        else:
            button_colour = GREEN
        pygame.draw.rect(screen,button_colour,reset_button,border_radius=8)
        draw_text("RESET",font,WHITE,reset_button.center)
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
    if (not game_over and pygame.time.get_ticks()<upgrade_message_until):
        draw_text(upgrade_message,font,YELLOW,(WIDTH//2,75))
    pygame.display.flip()

pygame.quit()
