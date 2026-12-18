import pygame
import random


class Enemy(pygame.sprite.Sprite):
   def __init__(self, SCREEN_WIDTH, y, sprite_sheet, scale):
       super().__init__()


       self.animation_list = []
       self.frame_index = 0
       self.update_time = pygame.time.get_ticks()


       self.direction = random.choice([-1, 1])
       self.flip = self.direction == 1


       animation_steps = 8


       for animation in range(animation_steps):
           image = sprite_sheet.get_image(animation, 0, 32, 32, (0, 0, 0))
           image = pygame.transform.flip(image, self.flip, False)
           image = pygame.transform.scale(image, (int(image.get_width() * scale), int(image.get_height() * scale)))
           self.animation_list.append(image)


       self.image = self.animation_list[self.frame_index]
       self.rect = self.image.get_rect()


       if self.direction == 1:
           self.rect.x = 0
       else:
           self.rect.x = SCREEN_WIDTH
       self.rect.y = y


   def update(self, scroll, SCREEN_WIDTH):
       ANIMATION_COOLDOWN = 50
       self.image = self.animation_list[self.frame_index]


       if pygame.time.get_ticks() - self.update_time > ANIMATION_COOLDOWN:
           self.update_time = pygame.time.get_ticks()
           self.frame_index += 1


       if self.frame_index >= len(self.animation_list):
           self.frame_index = 0


       self.rect.x += self.direction * 2
       self.rect.y += scroll


       if self.rect.right < 0 or self.rect.left > SCREEN_WIDTH:
           self.kill()
