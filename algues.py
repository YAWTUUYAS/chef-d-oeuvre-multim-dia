import pygame
import math
import random

class Algue:
    def __init__(self, image, x, y, scale, amp_factor):
        w = int(image.get_width() * scale)
        h = int(image.get_height() * scale)
        # smoothscale pour éviter l'aliasing sur les bords des algues
        self.base_image = pygame.transform.smoothscale(image, (w, h))

        self.base_x = x
        self.y = y

        # Paramètres uniques pour que chaque algue bouge différemment
        self.phase = random.uniform(0, 2 * math.pi)
        self.amplitude = random.uniform(15, 25) * amp_factor
        self.frequency = random.uniform(0.6, 1.0)
        self.rotation_max = random.uniform(5, 10) * amp_factor

    def update(self, screen, time, etime, width):
        # Mouvement de va-et-vient (TP4)
        s = math.sin(self.frequency * time + self.phase)
        offset_x = self.amplitude * s
        angle = self.rotation_max * s

        # Rotation
        image = pygame.transform.rotate(self.base_image, angle)
        
        # Positionnement par le bas (midbottom) pour simuler l'enracinement
        rect = image.get_rect(midbottom=(self.base_x + offset_x, self.y))
        screen.blit(image, rect)

class ChampAlgues:
    def __init__(self, screen, width, height, scale, amp_factor, spacing):
        self.screen = screen
        self.width = width
        self.height = height
        self.algues = []

        images = [
            pygame.image.load("assets/algue1.png").convert_alpha(),
            pygame.image.load("assets/algue2.png").convert_alpha(),
            pygame.image.load("assets/algue3.png").convert_alpha(),
        ]

        # On remplit tout l'écran car elles ne défilent plus
        for x in range(-50, width + 50, spacing):
            rand_x = x + random.randint(-15, 15)
            img = random.choice(images)
            self.algues.append(Algue(img, rand_x, height, scale, amp_factor))

    def update(self, time, etime):
        for algue in self.algues:
            algue.update(self.screen, time, etime, self.width)

class ParallaxAlgues:
    def __init__(self, screen, width, height):
        # 3 couches de profondeur avec des réglages différents
        self.layers = [
            ChampAlgues(screen, width, height, 0.25, 0.4, 15), # Fond
            ChampAlgues(screen, width, height, 0.35, 0.7, 20), # Milieu
            ChampAlgues(screen, width, height, 0.55, 1.2, 20), # Avant-plan
        ]

    def update(self, time, etime):
        for layer in self.layers:
            layer.update(time, etime)