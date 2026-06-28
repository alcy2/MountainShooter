import pygame
import sys
import random
import math
import os
from entities.Player import Player
from entities.Obstacle import Obstacle
from entities.Background import Background

pygame.init()
pygame.mixer.init()

WIDTH = 1280
HEIGHT = 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Monster in the snow")
clock = pygame.time.Clock()

WHITE = (255, 255, 255)
YELLOW = (255, 223, 0)
PURPLE = (128, 0, 128)
BLACK = (0, 0, 0)
GRAY = (50, 50, 50)
RED = (220, 30, 30)
GOLD = (255, 215, 0)


def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


try:
    font_title = pygame.font.Font(resource_path("assets/fonts/Planes_ValMore.ttf"), 72)
    font_menu = pygame.font.Font(resource_path("assets/fonts/Planes_ValMore.ttf"), 36)
    font_hud = pygame.font.Font(resource_path("assets/fonts/Planes_ValMore.ttf"), 24)
    font_alert = pygame.font.Font(resource_path("assets/fonts/Planes_ValMore.ttf"), 60)
except:
    font_title = pygame.font.SysFont("georgia", 80, bold=True)
    font_menu = pygame.font.SysFont("arial", 32, bold=True)
    font_hud = pygame.font.SysFont("arial", 26, bold=True)
    font_alert = pygame.font.SysFont("georgia", 64, bold=True)

try:
    menu_bg = pygame.image.load(resource_path("assets/images/menu_bg.png")).convert()
    menu_bg = pygame.transform.scale(menu_bg, (WIDTH, HEIGHT))
except pygame.error:
    menu_bg = pygame.Surface((WIDTH, HEIGHT))
    menu_bg.fill((30, 35, 45))


def play_music(music_path):
    try:
        pygame.mixer.music.load(resource_path(music_path))
        pygame.mixer.music.set_volume(0.4)
        pygame.mixer.music.play(-1)
    except pygame.error:
        print(f"Erro ao carregar som: {music_path}")


high_score = 0


def draw_text(text, font, color, surface, x, y, center=True):
    text_obj = font.render(text, True, color)
    text_rect = text_obj.get_rect()
    if center:
        text_rect.center = (x, y)
    else:
        text_rect.topleft = (x, y)
    surface.blit(text_obj, text_rect)


def main_menu():
    global high_score
    selected_option = 0
    options = ["NEW GAME", "SCORE", "EXIT"]

    play_music("assets/sounds/menu_music.mp3")

    while True:
        screen.blit(menu_bg, (0, 0))

        draw_text("Monster in the snow", font_title, PURPLE, screen, WIDTH // 2, 180)
        draw_text("CONTROLS:", font_hud, WHITE, screen, WIDTH // 2 - 200, 320, center=False)
        draw_text("Space: Jump Obstacles", font_hud, WHITE, screen, WIDTH // 2 - 200, 360, center=False)
        draw_text("Left / Right Arrows: Move Monster", font_hud, WHITE, screen, WIDTH // 2 - 200, 400, center=False)

        for i, option in enumerate(options):
            if i == selected_option:
                color = YELLOW
                text = f"| {option} |"
            else:
                color = WHITE
                text = option

            draw_text(text, font_menu, color, screen, WIDTH // 2, 490 + (i * 60))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key in [pygame.K_UP, pygame.K_w]:
                    selected_option = (selected_option - 1) % len(options)
                elif event.key in [pygame.K_DOWN, pygame.K_s]:
                    selected_option = (selected_option + 1) % len(options)
                elif event.key in [pygame.K_RETURN, pygame.K_SPACE]:
                    if selected_option == 0:
                        play_game()
                        play_music("assets/sounds/menu_music.mp3")
                    elif selected_option == 1:
                        show_scores()
                    elif selected_option == 2:
                        pygame.quit()
                        sys.exit()
        clock.tick(30)


def show_scores():
    showing = True
    while showing:
        screen.blit(menu_bg, (0, 0))

        draw_text("HIGH SCORES", font_title, PURPLE, screen, WIDTH // 2, 200)
        draw_text(f"Best Score: {high_score} jumps", font_menu, YELLOW, screen, WIDTH // 2, 380)
        draw_text("Press SPACE or ENTER to return", font_hud, WHITE, screen, WIDTH // 2, 550)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key in [pygame.K_SPACE, pygame.K_RETURN, pygame.K_ESCAPE]:
                    showing = False
        clock.tick(30)


def play_game():
    global high_score

    play_music("assets/sounds/gameplay_music_lvl1.mp3")

    bg = Background(WIDTH, HEIGHT, speed=5, image_path="assets/images/gameplay_bg.png")
    player = Player(150, HEIGHT - 180, width=70, height=90, image_path="assets/images/player_run.png")

    obstacles = []
    obstacle_timer = 0
    obstacle_cooldown = 120

    score = 0
    level = 1
    level_up_display_time = 0

    running = True

    while running:
        bg.update()
        bg.draw(screen)

        if not bg.usa_ground_img:
            pygame.draw.line(screen, GRAY, (0, HEIGHT - 90), (WIDTH, HEIGHT - 90), 5)

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.move_left()
        if keys[pygame.K_RIGHT]:
            player.move_right(WIDTH)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    player.jump()
                elif event.key == pygame.K_ESCAPE:
                    running = False

        player.update()
        player.draw(screen)

        # fases a cada 30 saltos
        target_level = level
        if score >= 120:
            pygame.mixer.music.stop()
            if score > high_score:
                high_score = score
            champion_screen()
            running = False
            continue
        elif score >= 90:
            target_level = 4
        elif score >= 60:
            target_level = 3
        elif score >= 30:
            target_level = 2

        if target_level != level:
            level = target_level
            bg.change_background(f"assets/images/gameplay_bg_lvl{level}.png")
            bg.change_ground(f"assets/images/ground_lvl{level}.png")
            play_music(f"assets/sounds/gameplay_music_lvl{level}.mp3")
            level_up_display_time = 120

        obstacle_timer += 1
        if obstacle_timer >= obstacle_cooldown:
            obstacle_timer = 0

            if level == 1:
                obstacle_cooldown = max(70, 120 - int(score * 1.6))
                speed_base = 8 + (score // 5)
            elif level == 2:
                obstacle_cooldown = max(60, 95 - int((score - 30) * 1.5))
                speed_base = 11 + ((score - 30) // 5)
            elif level == 3:
                obstacle_cooldown = max(50, 80 - int((score - 60) * 1.3))
                speed_base = 14 + ((score - 60) // 4)
            else:  # Level 4
                obstacle_cooldown = max(42, 65 - int((score - 90) * 1.1))
                speed_base = 17 + ((score - 90) // 3)

            size = random.randint(55, 80)
            new_obs = Obstacle(WIDTH, HEIGHT - 90 - size, width=size, height=size, speed=speed_base,
                               image_path="assets/images/obstacle.png")
            obstacles.append(new_obs)

        for obstacle in obstacles[:]:
            obstacle.update()
            obstacle.draw(screen)

            if player.rect.colliderect(obstacle.rect):
                if score > high_score:
                    high_score = score
                pygame.mixer.music.stop()
                game_over_screen(score)
                running = False

            if obstacle.rect.x < player.rect.x - obstacle.rect.width:
                score += 1
                obstacles.remove(obstacle)

        draw_text(f"Jumps: {score}", font_hud, WHITE, screen, 50, 40, center=False)
        draw_text(f"Level: {level}/4", font_hud, YELLOW, screen, WIDTH // 2 - 50, 40, center=False)
        draw_text(f"High Score: {high_score}", font_hud, YELLOW, screen, WIDTH - 200, 40, center=False)

        if level_up_display_time > 0:
            level_up_display_time -= 1
            if (level_up_display_time // 10) % 2 == 0:
                draw_text(f"LEVEL {level}!", font_alert, RED, screen, WIDTH // 2, HEIGHT // 3)

        pygame.display.flip()
        clock.tick(60)


def game_over_screen(score):
    waiting = True
    while waiting:
        screen.blit(menu_bg, (0, 0))

        draw_text("GAME OVER!", font_title, (200, 0, 0), screen, WIDTH // 2, 220)
        draw_text(f"You survived {score} jumps!", font_menu, WHITE, screen, WIDTH // 2, 350)
        draw_text("Press SPACE to play again", font_hud, YELLOW, screen, WIDTH // 2, 480)
        draw_text("Press ESC for Main Menu", font_hud, WHITE, screen, WIDTH // 2, 540)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    waiting = False
                    play_game()
                elif event.key == pygame.K_ESCAPE:
                    waiting = False
        clock.tick(30)


def champion_screen():
    try:
        champ_bg = pygame.image.load(resource_path("assets/images/gameplay_bg_lvl5.png")).convert()
        champ_bg = pygame.transform.scale(champ_bg, (WIDTH, HEIGHT))
    except pygame.error:
        champ_bg = pygame.Surface((WIDTH, HEIGHT))
        champ_bg.fill((20, 24, 40))

    play_music("assets/sounds/victory_music.mp3")

    particles = []
    for _ in range(100):
        particles.append({
            'x': random.randint(0, WIDTH),
            'y': random.randint(-HEIGHT, 0),
            'speed_y': random.uniform(2, 6),
            'speed_x': random.uniform(-1.5, 1.5),
            'size': random.randint(3, 8),
            'angle': random.uniform(0, 360),
            'rot_speed': random.uniform(2, 5)
        })

    waiting = True
    pulse_timer = 0

    while waiting:
        screen.blit(champ_bg, (0, 0))

        for p in particles:
            p['y'] += p['speed_y']
            p['x'] += p['speed_x']
            p['angle'] += p['rot_speed']

            if p['y'] > HEIGHT:
                p['y'] = random.randint(-50, -10)
                p['x'] = random.randint(0, WIDTH)

            p_surf = pygame.Surface((p['size'], p['size'] * 2), pygame.SRCALPHA)
            p_surf.fill(GOLD)
            rotated_surf = pygame.transform.rotate(p_surf, p['angle'])
            screen.blit(rotated_surf, (p['x'], p['y']))

        pulse_timer += 0.05
        pulse_scale = 1.0 + math.sin(pulse_timer) * 0.08

        draw_text("CHAMPION!", font_title, GOLD, screen, WIDTH // 2, 220)
        draw_text("You conquered Level 5!", font_menu, WHITE, screen, WIDTH // 2, 330)

        pulse_color = (
            int(155 + math.sin(pulse_timer * 2) * 100),
            int(155 + math.sin(pulse_timer * 2) * 100),
            0
        )
        draw_text("Press SPACE to return to menu", font_hud, pulse_color, screen, WIDTH // 2, 500)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key in [pygame.K_SPACE, pygame.K_RETURN, pygame.K_ESCAPE]:
                    waiting = False
        clock.tick(60)


if __name__ == "__main__":
    main_menu()