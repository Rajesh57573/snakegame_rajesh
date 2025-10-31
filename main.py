import pygame
import random
import os

pygame.mixer.init()

pygame.init()

# Colors
white = (255, 255, 255)
red = (255, 0, 0)
green = (0, 255, 0)
blue = (0, 0, 255)
black = (0, 0, 0)

# Game Window
screen_width = 800
screen_height = 600
game_window = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Snake Game")

# Game Background
bg_img = pygame.image.load("assets/bg.jpg")
intro_img = pygame.image.load("assets/nake.png")
game_over_img = pygame.image.load("assets/gameover.png")
bg_img = pygame.transform.scale(bg_img, (screen_width, screen_height)).convert_alpha()
intro_img = pygame.transform.scale(intro_img, (screen_width, screen_height)).convert_alpha()
game_over_img = pygame.transform.scale(game_over_img, (screen_width, screen_height)).convert_alpha()
pygame.mixer.music.load(os.path.join("assets", "Music_wc.mp3"))
pygame.mixer.music.play()

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)


def text_screen(text, color, x, y):
    screen_text = font.render(text, True, color)
    game_window.blit(screen_text, [x, y])


def snake(game_window, color, snk_list, snake_size):
    for x, y in snk_list:
        pygame.draw.rect(game_window, color, [x, y, snake_size, snake_size])

def food(game_window, color, food_x, food_y, food_radius):
    pygame.draw.circle(game_window, red, [food_x, food_y], food_radius)

def welcome():
    exit_game = False
    while not exit_game:
        # game_window.fill((110, 50, 240))
        # text_screen("Welcome to Snake Game!", white, 210, 250)
        # text_screen("Press Space Bar To Play", white, 220, 290)
        game_window.blit(intro_img, (0, 0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit_game = True

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    pygame.mixer.music.load(os.path.join("assets", "Music_bgm.mp3"))
                    pygame.mixer.music.play()
                    game_loop()

        pygame.display.update()
        clock.tick(60)

# Game Loop
def game_loop():
    # Game specific variables
    exit_game = False
    game_over = False
    snake_x = 105
    snake_y = 65
    snake_size = 18
    velocity_x = 0
    velocity_y = 0
    fps = 60
    food_x = random.randint(40, screen_width//2)
    food_y = random.randint(40, screen_height//2)
    food_radius = 9
    score = 0
    snk_list = []
    snk_length = 1

    if(not os.path.exists("highscore.txt")):
        with open("highscore.txt", "w") as f:
            f.write("0")

    with open("highscore.txt", "r") as f:
        highscore = f.read()

    while not exit_game:
        if game_over:
            with open("highscore.txt", "w") as f:
                f.write(str(highscore))
            game_window.blit(game_over_img, (0, 0))
            # game_window.fill(white)
            # text_screen("Game Over! Press Enter To Continue", red, 150, 250)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        pygame.mixer.music.load(os.path.join("assets", "Music_bgm.mp3"))
                        pygame.mixer.music.play()
                        welcome()

        else:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RIGHT:
                        velocity_x = 5
                        velocity_y = 0

                    if event.key == pygame.K_LEFT:
                        velocity_x = -5
                        velocity_y = 0

                    if event.key == pygame.K_UP:
                        velocity_y = -5
                        velocity_x = 0

                    if event.key == pygame.K_DOWN:
                        velocity_y = 5
                        velocity_x = 0

                    if event.key == pygame.K_q:
                        exit_game = True

            snake_x += velocity_x
            snake_y += velocity_y

            if abs(snake_x - food_x) < 20 and abs(snake_y - food_y) < 20:
                score += 10
                food_x = random.randint(40, screen_width//2)
                food_y = random.randint(40, screen_height//2)
                snk_length += 5
                if score > int(highscore):
                    highscore = score

            head = [snake_x, snake_y]
            snk_list.append(head)

            if len(snk_list) > snk_length:
                del snk_list[0]

            if snake_x < 0 or snake_x > screen_width or snake_y < 0 or snake_y > screen_height:
                game_over = True
                pygame.mixer.music.load(os.path.join("assets", "game_over.mp3"))
                pygame.mixer.music.play()

            if head in snk_list[:-1]:
                game_over = True
                pygame.mixer.music.load(os.path.join("assets", "game_over.mp3"))
                pygame.mixer.music.play()

            game_window.fill(green)
            game_window.blit(bg_img, (0, 0))
            snake(game_window, black, snk_list, snake_size)
            food(game_window, red, food_x, food_y, food_radius)
            text_screen("Score: " + str(score) + "  High Score: " + str(highscore), white, 5, 5)
        pygame.display.update()
        clock.tick(fps)

    pygame.quit()
    quit()

welcome()
