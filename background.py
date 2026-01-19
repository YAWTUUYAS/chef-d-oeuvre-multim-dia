import pygame
from PIL import Image

class MarineBackground:
    def __init__(self, context):
        self.context = context
        
        # 1. Charger l'image avec PIL (TP2)
        img_pil = Image.open("assets/background_marin.png")
        
        # 2. Définir le facteur de pixelisation (plus le nombre est petit, plus c'est pixelisé)
        pixel_size = 10 
        small_size = (context.width // pixel_size, context.height // pixel_size)
        
        # 3. Réduction puis Agrandissement avec Image.NEAREST
        # C'est cette étape qui crée l'effet Pixel Art
        img_small = img_pil.resize(small_size, resample=Image.BILINEAR) # Lissage pour la réduction
        img_pixel = img_small.resize((context.width, context.height), resample=Image.NEAREST) # Rendu net pour l'agrandissement
        
        # 4. Conversion pour Pygame
        mode = img_pixel.mode
        data = img_pixel.tobytes()
        self.image = pygame.image.fromstring(data, img_pixel.size, mode).convert()
        
        self.rect = self.image.get_rect(topleft=(0, 0))

    def update(self, time, etime, loops):
        self.context.screen.blit(self.image, self.rect)
        return True