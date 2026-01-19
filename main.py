import pygame
import time
from scene import scene_init, scene_frame

pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Méduse — Chef d'œuvre multimédia")

clock = pygame.time.Clock()

class Context:
    def __init__(self):
        self.width = WIDTH
        self.height = HEIGHT
        self.screen = screen

context = Context()
scene_init(context)

start_time = time.time()
loops = 0
running = True

while running:
    etime = clock.tick(60) / 1000.0
    time_now = time.time() - start_time

    # ON SUPPRIME LA BOUCLE D'ÉVÉNEMENTS ICI
    # C'est scene_frame qui va gérer le QUIT et le CLIC
    
    if not scene_frame(context, time_now, etime, loops):
        running = False

    pygame.display.flip()
    loops += 1

pygame.quit()