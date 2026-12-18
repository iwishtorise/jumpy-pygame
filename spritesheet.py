import pygame


class SpriteSheet:
   def __init__(self, image):
       self.sheet = image  # Guarda a imagem da spritesheet


   def get_image(self, frame, row, width, height, color):
       image = pygame.Surface((width, height), pygame.SRCALPHA)  # Cria uma superfície transparente
       image.blit(self.sheet, (0, 0), (frame * width, row * height, width, height))  # Copia a parte da spritesheet para a superfície
       return image
