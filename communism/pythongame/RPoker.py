
import sys
import pygame
# 1. ИНИЦИАЛИЗАЦИЯ И НАСТРОЙКИ ОКНА
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Пинг-Понг: Практическая работа")
clock = pygame.time.Clock()
FPS = 60
# Цвета (RGB)
COLOR_BG = (20, 20, 20)
COLOR_WHITE = (255, 255, 255)
COLOR_GREEN = (0, 255, 128)
# Настройки объектов
PADDLE_WIDTH, PADDLE_HEIGHT = 15, 100
paddle_speed = 7
ai_speed = 5
left_y = (HEIGHT - PADDLE_HEIGHT) // 2
right_y = (HEIGHT - PADDLE_HEIGHT) // 2
BALL_SIZE = 15
ball_x = WIDTH // 2 - BALL_SIZE // 2
ball_y = HEIGHT // 2 - BALL_SIZE // 2
ball_speed_x = 5
ball_speed_y = 5
score_left = 0
score_right = 0
game_state = 'MENU'
game_mode = 1
#?
#/
# Шрифты
font_large = pygame.font.SysFont("Arial", 60, bold=True)
font_medium = pygame.font.SysFont("Arial", 40)
def reset_ball():
    """Сброс мяча в центр."""
    global ball_x, ball_y, ball_speed_x, ball_speed_y
    ball_x = WIDTH // 2 - BALL_SIZE // 2
    ball_y = HEIGHT // 2 - BALL_SIZE // 2
    ball_speed_x = 5 if ball_speed_x < 0 else -5
    ball_speed_y = 5 if ball_speed_y > 0 else -5
# ГЛАВНЫЙ ЦИКЛ ИГРЫ
running = True
while running:
    # Заливка фона в начале каждого кадра
    screen.fill(COLOR_BG)
    # ОБРАБОТКА НАЖАТИЙ (СОБЫТИЙ)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if game_state == 'MENU':
        # ЧТО ЗА ПУСТОЕ МЕСТО? вы что долбанулисЯ?
                if event.key == pygame.K_1:
                    game_mode = 1
                    game_state = 'GAMEPLAY'
                elif event.key == pygame.K_2:
                    game_mode = 2
                    game_state = 'GAMEPLAY'
            elif game_state == 'GAME_OVER':
                if event.key == pygame.K_SPACE:
                    game_state = 'MENU'
                    score_left, score_right = 0, 0

    # ЛОГИКА ИГРОВОГО ПРОЦЕССА
    if game_state == 'GAMEPLAY':
        keys = pygame.key.get_pressed()

        # Движение игрока 1 (W/S)
        if keys[pygame.K_w] and left_y > 0:
            left_y -= paddle_speed
        if keys[pygame.K_s] and left_y < HEIGHT - PADDLE_HEIGHT:
            left_y += paddle_speed
        # Движение игрока 2 или ИИ
        if game_mode == 2:
            if keys[pygame.K_UP] and right_y > 0:
                right_y -= paddle_speed
            if keys[pygame.K_DOWN] and right_y < HEIGHT - PADDLE_HEIGHT:
                right_y += paddle_speed
        else:
            # Алгоритм ИИ
            if ball_y + BALL_SIZE//2 < right_y + PADDLE_HEIGHT//2 and right_y > 0:
                right_y -= ai_speed
            if ball_y + BALL_SIZE//2 > right_y + PADDLE_HEIGHT//2 and right_y < HEIGHT - PADDLE_HEIGHT:
                right_y += ai_speed 

        # Движение мяча
        ball_x += ball_speed_x
        ball_y += ball_speed_y
        # Отскок от стен
        if ball_y <= 0 or ball_y >= HEIGHT - BALL_SIZE:
            ball_speed_y *= -1
        # Области коллизий
        ball_rect = pygame.Rect(ball_x, ball_y, BALL_SIZE, BALL_SIZE)
        left_rect = pygame.Rect(30, left_y, PADDLE_WIDTH, PADDLE_HEIGHT)
        right_rect = pygame.Rect(WIDTH - 30 - PADDLE_WIDTH, right_y, PADDLE_WIDTH, PADDLE_HEIGHT)
        # Отскок от ракеток с ускорением мяча
        if ball_rect.colliderect(left_rect) or ball_rect.colliderect(right_rect):
            ball_speed_x *= -1
            ball_speed_x *= 1.08
            ball_speed_y *= 1.08
        # Проверка голов
        if ball_x < 0:
            score_right += 1
            reset_ball()
        elif ball_x > WIDTH:
            score_left += 1
            reset_ball()
        # Лимит очков для победы

        if score_left >= 5 or score_right >= 5:
            game_state = 'GAME_OVER'
 # ОТРИСОВКА ЭКРАНОВ
    if game_state == 'MENU':
        title = font_large.render("ПИНГ-ПОНГ", True, COLOR_WHITE)
        txt1 = font_medium.render("Нажмите 1 — Игра против ПК", True, COLOR_GREEN)
        txt2 = font_medium.render("Нажмите 2 — Игра на двоих", True, COLOR_WHITE)
        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 150))
        screen.blit(txt1, (WIDTH // 2 - txt1.get_width() // 2, 280))
        screen.blit(txt2, (WIDTH // 2 - txt2.get_width() // 2, 360))
    elif game_state == 'GAMEPLAY':
        pygame.draw.line(screen, COLOR_WHITE, (WIDTH // 2, 0), (WIDTH // 2,
        HEIGHT), 2)
        pygame.draw.rect(screen, COLOR_WHITE, left_rect)
        pygame.draw.rect(screen, COLOR_WHITE, right_rect)
        pygame.draw.ellipse(screen, COLOR_WHITE, ball_rect)
        s_left = font_medium.render(str(score_left), True, COLOR_WHITE)
        s_right = font_medium.render(str(score_right), True, COLOR_WHITE)
        screen.blit(s_left, (WIDTH // 4, 20))
        screen.blit(s_right, (3 * WIDTH // 4, 20))
    elif game_state == 'GAME_OVER':
        winner = "Победил Игрок 1!" if score_left >= 5 else "Победил Игрок 2!"
        win_title = font_large.render(winner, True, COLOR_GREEN)
        retry_txt = font_medium.render("Пробел — Выйти в меню", True, COLOR_WHITE)
        screen.blit(win_title, (WIDTH // 2 - win_title.get_width() // 2, 200))
        screen.blit(retry_txt, (WIDTH // 2 - retry_txt.get_width() // 2, 350))
    # Обновление дисплея
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()

# import shutil
# shutil.move("../../Rpook.py", "RPoker2.py")

#Где реакция? Реакция-то где?