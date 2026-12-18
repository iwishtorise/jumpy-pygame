import pygame  # biblioteca principal de jogos

import random  # usado para aleatoriedade
import os  # usado para verificar ficheiros
from pygame import mixer  # usado para música e efeitos sonoros
from spritesheet import SpriteSheet  # classe personalizada para sprites
from enemy import Enemy  # classe de inimigo


# inicializar o mixer e o pygame
mixer.init()
pygame.init()


# criar janela do jogo
SCREEN_WIDTH = 350
SCREEN_HEIGHT = 500
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Jumpy")  # título da janela


# definir taxa de frames por segundo
clock = pygame.time.Clock()
FPS = 60


# carregar música e efeitos sonoros
pygame.mixer.music.load('assets/Monkeys-Spinning-Monkeys(chosic.com).mp3')
pygame.mixer.music.set_volume(0.0)
pygame.mixer.music.play(-1, 0.0)  # toca em loop
jump_fx = pygame.mixer.Sound('assets/cartoon-jump-6462.mp3')
jump_fx.set_volume(0.0)
death_fx = pygame.mixer.Sound('assets/animal-dying-sound-281658.mp3')
death_fx.set_volume(0.0)

        
# variáveis do jogo
SCROLL_THRESH = 200  # valor que define quando o ecrã começa a rolar
GRAVITY = 0.8  # força da gravidade
MAX_PLATFORMS = 10  # número máximo de plataformas ativas
scroll = 0  # valor de rolagem atual
bg_scroll = 0  # valor de rolagem do fundo
game_over = False
score = 0
fade_counter = 0


# carregar pontuação mais alta
if os.path.exists('pastaTeste/score.txt'):
   with open('pastaTeste/score.txt', 'r') as f:
       content = f.read().strip()
       if content.isdigit():
           high_score = int(content)
       else:
           high_score = 0
else:
   high_score = 0  # se não houver ficheiro, começa em 0


# definir cores RGB
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
PANEL = (153, 217, 234)


# fontes para texto
font_small = pygame.font.SysFont('Lucida Sans', 20)
font_big = pygame.font.SysFont('Lucida Sans', 24)


# carregar imagens
bg_image = pygame.image.load("assets/Captura de ecrã 2025-05-19 223216.png")
jumpy_image = pygame.image.load("assets/Jump (32x32).png")
jumpy2_image = pygame.image.load("assets/Jump2 (32x32).png")
jumpy3_image = pygame.image.load("assets/Jump3 (32x32).png")
jumpy4_image = pygame.image.load("assets/Jump4 (32x32).png")
platform_image = pygame.image.load("assets/Pad_02_1.png")
bird_sheet_img = pygame.image.load("assets/bird.png")
bird_sheet = SpriteSheet(bird_sheet_img)
bird_image = bird_sheet.get_image(0, 0, 32, 32, (0, 0, 0))  # sprite do pássaro


# função para desenhar texto no ecrã
def draw_text(text, font, text_col, x, y, center=False):
   img = font.render(text, True, text_col)
   if center:
       x = SCREEN_WIDTH // 2 - img.get_width() // 2
   screen.blit(img, (x, y))


# desenhar o painel superior com a pontuação
def draw_panel():
   pygame.draw.rect(screen, PANEL, (0, 0, SCREEN_WIDTH, 30))
   pygame.draw.line(screen, WHITE, (0, 30), (SCREEN_WIDTH, 30), 2)
   draw_text('Pontuação: '+ str(int(score)), font_small, BLACK, 0, 0)


# função para desenhar o fundo do jogo com rolagem vertical
def draw_bg(bg_scroll):
   bg_height = bg_image.get_height()
   for i in range(-1, SCREEN_HEIGHT // bg_height + 2):
       screen.blit(bg_image, (0, i * bg_height + bg_scroll % bg_height - bg_height))


# classe do jogador
class Player():
   def __init__(self, x, y):
       self.image = pygame.transform.scale(jumpy_image, (45, 45))
       self.width = 25
       self.height = 40
       self.rect = pygame.Rect(0, 0, self.width, self.height)
       self.rect.center = (x, y)
       self.vel_y = 0  # velocidade vertical
       self.flip = False  # orientação da imagem


   def move(self):
       global scroll
       dx = 0
       dy = 0
       scroll = 0


       # controlo com teclado
       key = pygame.key.get_pressed()
       if key[pygame.K_LEFT]:
           dx = -7
           self.flip = True
       if key[pygame.K_RIGHT]:
           dx = 7
           self.flip = False


       # impedir que saia do ecrã
       if self.rect.left + dx < 0:
           dx = -self.rect.left
       if self.rect.right + dx > SCREEN_WIDTH:
           dx = SCREEN_WIDTH - self.rect.right


       self.vel_y += GRAVITY
       dy += self.vel_y


       # colisão com plataformas
       for platform in platform_group:
           if self.rect.colliderect(platform.rect) and self.vel_y > 0:
               self.rect.bottom = platform.rect.top
               dy = 0
               self.vel_y = -15
               jump_fx.play()


       # rolagem do fundo
       if self.rect.top <= SCROLL_THRESH and self.vel_y < 0:
           scroll = -dy


       self.rect.x += dx
       self.rect.y += dy + scroll


       self.mask = pygame.mask.from_surface(self.image)


       return scroll


   def draw(self):
       screen.blit(pygame.transform.flip(self.image, self.flip, False), self.rect)


# classe para plataformas
class Platform(pygame.sprite.Sprite):
   def __init__(self, x, y, width, moving):
       super().__init__()
       self.image = pygame.transform.scale(platform_image, (width, 10))
       self.moving = moving
       self.move_counter = random.randint(0, 50)
       self.direction = random.choice([-1, 1])
       self.speed = random.randint(1, 2)
       self.rect = self.image.get_rect()
       self.rect.x = x
       self.rect.y = y


   def update(self, scroll):
       # movimento horizontal se for móvel
       if self.moving == True:
           self.move_counter += 1
           self.rect.x += self.direction * self.speed


       if self.move_counter > 100 or self.rect.left < 0 or self.rect.right > SCREEN_WIDTH:
           self.direction *= -1
           self.move_counter = 0


       # mover com o fundo
       self.rect.y += scroll


       if self.rect.top > SCREEN_HEIGHT:
           self.kill()  # remove a plataforma


# instanciar jogador e grupos
jumpy = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 60)
platform_group = pygame.sprite.Group()
platform = Platform(SCREEN_WIDTH // 2 - 50, SCREEN_HEIGHT - 50, 100, False)
platform_group.add(platform)
enemy_group = pygame.sprite.Group()


# menu inicial
menu_active = True
selected_character_index = 0


characters = [
   pygame.transform.scale(jumpy_image, (45, 45)),
   pygame.transform.scale(jumpy2_image, (45, 45)),
   pygame.transform.scale(jumpy3_image, (45, 45)),
   pygame.transform.scale(jumpy4_image, (45, 45))
]


while menu_active:
   for event in pygame.event.get():
       if event.type == pygame.QUIT:
           menu_active = False
           run = False
       if event.type == pygame.KEYDOWN:
           if event.key == pygame.K_LEFT:
               selected_character_index = (selected_character_index - 1) % len(characters)
           if event.key == pygame.K_RIGHT:
               selected_character_index = (selected_character_index + 1) % len(characters)
           if event.key == pygame.K_RETURN:
               menu_active = False
               jumpy.image = characters[selected_character_index]


   draw_bg(0)
   draw_text("Jumpy Game V2", font_big, BLACK, 0, 30, center=True)
   draw_text("Selecione seu personagem", font_big, BLACK, 0, 70, center=True)
   draw_text("Use ← → para escolher e Enter para começar", font_small, WHITE, 0, 420, center=True)
   selected_image = characters[selected_character_index]
   screen.blit(selected_image, (SCREEN_WIDTH // 2 - selected_image.get_width() // 2, 140))
   pygame.display.update()


# ciclo principal do jogo
run = True
while run:
   clock.tick(FPS)


   for event in pygame.event.get():
       if event.type == pygame.QUIT:
           run = False


   if not game_over:
       scroll = jumpy.move()
       bg_scroll += scroll
       if bg_scroll >= 600:
           bg_scroll = 0
       draw_bg(bg_scroll)


       # gerar plataformas
       if len(platform_group) < MAX_PLATFORMS:
           p_w = random.randint(40, 60)
           p_x = random.randint(0, SCREEN_WIDTH - p_w)
           p_y = min([p.rect.y for p in platform_group]) - random.randint(80, 120)
           p_type = random.randint(1, 2)
           p_moving = p_type == 1 and score > 1500
           new_platform = Platform(p_x, p_y, p_w, p_moving)
           platform_group.add(new_platform)


       # gerar inimigos se necessário
       if len(enemy_group) == 0 and score > 4000:
           enemy = Enemy(SCREEN_WIDTH, 100, bird_sheet, 1.5)
           enemy_group.add(enemy)


       enemy_group.update(scroll, SCREEN_WIDTH)
       platform_group.update(scroll)
       platform_group.draw(screen)


       if scroll > 0:
           score += scroll


       pygame.draw.line(screen, WHITE, (0, score - high_score + SCROLL_THRESH), (SCREEN_WIDTH, score - high_score + SCROLL_THRESH), 3)
       draw_text('Pontuação Mais Alta', font_small, BLACK, SCREEN_WIDTH - 255, score - high_score + SCROLL_THRESH)


       jumpy.draw()
       enemy_group.draw(screen)
       draw_panel()


       if jumpy.rect.top > SCREEN_HEIGHT:
           game_over = True
           death_fx.play()

       if pygame.sprite.spritecollide(jumpy, enemy_group, False, pygame.sprite.collide_mask):
           game_over = True
           death_fx.play()


   else:
       if fade_counter < SCREEN_WIDTH:
           fade_counter += 5
           for y in range(0, 6, 2):
               pygame.draw.rect(screen, BLACK, (0, y * 100, fade_counter, 100))
               pygame.draw.rect(screen, BLACK, (SCREEN_WIDTH - fade_counter, (y + 1) * 100, SCREEN_WIDTH, 100))
       else:
           draw_text("Fim de Jogo", font_big, WHITE, 100, 200)
           draw_text(f'Pontuação: {score:.0f}', font_big, WHITE, 100, 250)
           draw_text('Pressione "Espaço" para reiniciar', font_small, WHITE, 23, 300)


           if score > high_score:
               high_score = score
               score_path = os.path.join(os.path.dirname(__file__), 'pastaTeste', 'score.txt')
               with open(score_path, 'w') as file:
                   file.write(str(high_score))


           key = pygame.key.get_pressed()
           if key[pygame.K_SPACE]:
               scroll = 0
               bg_scroll = 0
               game_over = False
               score = 0
               fade_counter = 0
               player_height = 40
               initial_platform_y = SCREEN_HEIGHT - 50
               jumpy.rect.center = (SCREEN_WIDTH // 2, initial_platform_y - player_height // 2)
               enemy_group.empty()
               platform_group.empty()
               initial_platform = Platform(SCREEN_WIDTH // 2 - 50, initial_platform_y, 100, False)
               platform_group.add(initial_platform)
               for i in range(MAX_PLATFORMS - 1):
                   p_w = random.randint(40, 60)
                   p_x = random.randint(0, SCREEN_WIDTH - p_w)
                   p_y = initial_platform_y - (i + 1) * 80
                   platform = Platform(p_x, p_y, p_w, False)
                   platform_group.add(platform)


   pygame.display.update()


pygame.quit()
