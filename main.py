# Example file showing a circle moving on screen
import pygame

#hola
#hola2

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
MOVEMENT_SPEED = 2
JUMPING_SPEED = 15
FLOOR_Y_COORD = 600
time_in_air = 0
direction = 1
valid_dash = True
dash_cooldown = 0

player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
player_speed = pygame.Vector2(0, 0)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("black")

    pygame.draw.circle(screen, "red", player_pos, 40)

    player_speed.x *= 0.9
    player_speed.y += 0.4  # gravity effect
    player_pos += player_speed

    time_in_air += 1
    if dash_cooldown > 0:
        dash_cooldown -= 1

    if player_pos.y > FLOOR_Y_COORD:
        player_pos.y -= (player_pos.y - FLOOR_Y_COORD)
        player_speed.y = 0
        time_in_air = 0
        valid_dash = True

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and time_in_air == 0:
        player_speed.y -= JUMPING_SPEED
    if keys[pygame.K_a]:
        player_speed.x -= MOVEMENT_SPEED
        direction = -1
    if keys[pygame.K_d]:
        player_speed.x += MOVEMENT_SPEED
        direction = 1

    if keys[pygame.K_q] and valid_dash:
        player_speed.x += 20 * direction
        valid_dash = False


    clock.tick(60)

    pygame.display.flip()

pygame.quit()