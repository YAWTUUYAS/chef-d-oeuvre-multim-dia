import pygame
import math
import random
from PIL import Image

class Meduse:
    def __init__(self, context, x, y, size_factor=1.0):
        self.context = context
        self.size_factor = size_factor
        
        # Charger l'image en mode Palette (P)
        self.img_pil = Image.open("assets/meduse_palette_exact.png").convert("P")
        
        # --- LOGIQUE DE PALETTE ---
        pal_A = list(self.img_pil.getpalette())
        pal_B = pal_A[:]

        def copy_color(p_src, idx_src, p_dest, idx_dest):
            p_dest[idx_dest*3 : idx_dest*3+3] = p_src[idx_src*3 : idx_src*3+3]

        def swap_colors(palette, idx1, idx2):
            palette[idx1*3 : idx1*3+3], palette[idx2*3 : idx2*3+3] = \
            palette[idx2*3 : idx2*3+3], palette[idx1*3 : idx1*3+3]

        # Mutation de couleurs
        copy_color(pal_A, 1, pal_B, 3) 
        copy_color(pal_A, 2, pal_B, 4) 
        copy_color(pal_A, 3, pal_B, 5) 
        copy_color(pal_A, 4, pal_B, 6) 
        swap_colors(pal_B, 10, 8)
        swap_colors(pal_B, 11, 9)

        self.palettes = [pal_A, pal_B]

        # --- TAILLE ET POSITION ---
        self.base_x = x
        self.base_y = y
        self.width = int(150 * size_factor)
        ratio = self.width / float(self.img_pil.size[0])
        self.height = int(float(self.img_pil.size[1]) * ratio)
        
        # Redimensionnement haute qualité
        self.img_pil = self.img_pil.resize((self.width, self.height), Image.NEAREST)
        self.time_offset = random.uniform(0, 2 * math.pi)

    def update(self, time, etime, loops):
        # Animation Palette
        idx = int(time * 1.5) % len(self.palettes)
        self.img_pil.putpalette(self.palettes[idx])

        # Conversion vers Pygame
        rgba_img = self.img_pil.convert("RGBA")
        surface = pygame.image.fromstring(rgba_img.tobytes(), (self.width, self.height), "RGBA")

        # Flottement : les petites méduses bougent plus vite
        vitesse = 0.7 / self.size_factor
        amplitude = 12 * self.size_factor
        y_osc = math.sin((time * vitesse) + self.time_offset) * amplitude
        
        self.context.screen.blit(surface, (self.base_x, self.base_y + y_osc))
        return True