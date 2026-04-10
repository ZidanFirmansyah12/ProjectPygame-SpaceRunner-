import pygame
import random

pygame.init()
pygame.mixer.init()

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 800
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Space Runner")

WHITE = (255, 255, 255)
YELLOW = (255, 215, 0)
RED = (255, 50, 50)
BLACK = (0, 0, 0)

# Load Asset
def load_asset(name, width, height):
    try:
        img = pygame.image.load(name).convert_alpha()
        return pygame.transform.scale(img, (width, height))
    except:
        surf = pygame.Surface([width, height])
        surf.fill(WHITE)
        return surf

BG_IMG = load_asset("space_bg.png", SCREEN_WIDTH, SCREEN_HEIGHT)
PLAYER_IMG = load_asset("player_ship.png", 60, 45)
ENEMY_IMG = load_asset("enemy_meteorite.png", 40, 36)

try:
    pygame.mixer.music.load("bgm.ogg")
    pygame.mixer.music.play(-1)
    pygame.mixer.music.set_volume(0.8)
except:
    print("File audio tidak ditemukan!")

crash_sound = pygame.mixer.Sound("crash.mp3")

# PBO & Inheritance
class Entity(pygame.sprite.Sprite):
    def __init__(self, image):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()

class Player(Entity):
    def __init__(self):
        super().__init__(PLAYER_IMG)
        self.rect.centerx = SCREEN_WIDTH // 2
        self.rect.bottom = SCREEN_HEIGHT - 20
        self.speed = 7

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < SCREEN_WIDTH:
            self.rect.x += self.speed

class Enemy(Entity):
    def __init__(self):
        super().__init__(ENEMY_IMG)
        self.reset_enemy()

    def reset_enemy(self):
        self.rect.x = random.randrange(SCREEN_WIDTH - self.rect.width)
        self.rect.y = random.randrange(-400, -50)
        self.speed = random.randint(4, 9)

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > SCREEN_HEIGHT:
            self.reset_enemy()

# Object & Setup
all_sprites = pygame.sprite.Group()
enemies = pygame.sprite.Group()

player = Player()
all_sprites.add(player)

for i in range(12):
    enemy = Enemy()
    all_sprites.add(enemy)
    enemies.add(enemy)

font_lg = pygame.font.SysFont("Impact", 60)
font_sm = pygame.font.SysFont("Arial", 25)

# Game Loop
running = True
clock = pygame.time.Clock()
score = 0
game_state = "START"

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if game_state == "START" and event.key == pygame.K_RETURN:
                game_state = "PLAYING"
                score = 0
            elif game_state == "GAMEOVER" and event.key == pygame.K_r:
                pygame.mixer.music.play(-1)
                game_state = "START"
                for e in enemies: e.reset_enemy()
                player.rect.centerx = SCREEN_WIDTH // 2

    if game_state == "PLAYING":
        all_sprites.update()
        if pygame.sprite.spritecollide(player, enemies, False):
            crash_sound.play()
            pygame.mixer.music.stop()
            game_state = "GAMEOVER"
        score += 1

    screen.blit(BG_IMG, (0, 0))

    if game_state == "START":
        title = font_lg.render("SPACE RUNNER", True, YELLOW)
        screen.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, 350)))
        hint = font_sm.render("Press ENTER to Start", True, WHITE)
        screen.blit(hint, hint.get_rect(center=(SCREEN_WIDTH // 2, 450)))

    elif game_state == "PLAYING":
        all_sprites.draw(screen)
        score_txt = font_sm.render(f"Score: {score // 10}", True, WHITE)
        screen.blit(score_txt, (15, 15))

    elif game_state == "GAMEOVER":
        all_sprites.draw(screen)
        over_txt = font_lg.render("GAME OVER", True, RED)
        screen.blit(over_txt, over_txt.get_rect(center=(SCREEN_WIDTH // 2, 350)))
        restart_txt = font_sm.render("Press 'R' to Return to Menu", True, WHITE)
        screen.blit(restart_txt, restart_txt.get_rect(center=(SCREEN_WIDTH // 2, 450)))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()