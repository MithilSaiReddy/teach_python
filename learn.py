import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My Pong Game")
clock = pygame.time.Clock()

# --- Background (tiled) ---
bg_tile = pygame.image.load("kenney_rolling-ball-assets/PNG/Default/background_brown.png").convert()
bg_tile = pygame.transform.scale(bg_tile, (64, 64))
bg_width, bg_height = bg_tile.get_size()

# --- Ball ---
ball_image = pygame.image.load("kenney_rolling-ball-assets/PNG/Default/ball_blue_large.png").convert_alpha()
ball_image = pygame.transform.scale(ball_image, (32, 32))
ball_rect = ball_image.get_rect(center=(WIDTH // 2, HEIGHT // 2))
dx, dy = 4, 4

# --- Paddles (same sprite, stretched to paddle size) ---
paddle_image = pygame.image.load("kenney_rolling-ball-assets/PNG/Default/block_large.png").convert_alpha()
paddle_image = pygame.transform.scale(paddle_image, (15, 100))
left_paddle = paddle_image.get_rect(topleft=(25, HEIGHT // 2 - 50))
right_paddle = paddle_image.get_rect(topleft=(WIDTH - 40, HEIGHT // 2 - 50))
paddle_speed = 6

# --- Score ---
left_score = 0
right_score = 0
font = pygame.font.SysFont(None, 48)


def draw_background():
    for x in range(0, WIDTH, bg_width):
        for y in range(0, HEIGHT, bg_height):
            window.blit(bg_tile, (x, y))


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # left paddle: W/S
    if keys[pygame.K_w] and left_paddle.top > 0:
        left_paddle.y -= paddle_speed
    if keys[pygame.K_s] and left_paddle.bottom < HEIGHT:
        left_paddle.y += paddle_speed

    # right paddle: Up/Down arrows
    if keys[pygame.K_UP] and right_paddle.top > 0:
        right_paddle.y -= paddle_speed
    if keys[pygame.K_DOWN] and right_paddle.bottom < HEIGHT:
        right_paddle.y += paddle_speed

    # move ball
    ball_rect.x += dx
    ball_rect.y += dy

    # bounce off top/bottom
    if ball_rect.top <= 0 or ball_rect.bottom >= HEIGHT:
        dy *= -1

    # bounce off either paddle
    if ball_rect.colliderect(left_paddle) or ball_rect.colliderect(right_paddle):
        dx *= -1

    # left paddle missed -> right player scores
    if ball_rect.left <= 0:
        ball_rect.center = (WIDTH // 2, HEIGHT // 2)
        dx *= -1
        right_score += 1

    # right paddle missed -> left player scores
    if ball_rect.right >= WIDTH:
        ball_rect.center = (WIDTH // 2, HEIGHT // 2)
        dx *= -1
        left_score += 1

    # draw everything
    draw_background()
    window.blit(ball_image, ball_rect)
    window.blit(paddle_image, left_paddle)
    window.blit(paddle_image, right_paddle)

    left_text = font.render(str(left_score), True, (255, 255, 255))
    right_text = font.render(str(right_score), True, (255, 255, 255))
    window.blit(left_text, (WIDTH // 4, 20))
    window.blit(right_text, (WIDTH * 3 // 4, 20))

    pygame.display.update()
    clock.tick(60)

pygame.quit()