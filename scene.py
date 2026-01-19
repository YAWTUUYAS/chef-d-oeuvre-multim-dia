import pygame
import math
from background import MarineBackground
from algues import ParallaxAlgues
from meduse import Meduse
from taquin import Taquin

class Scene:
    def __init__(self, context):
        self.context = context
        self.buffer = pygame.Surface((context.width, context.height))
        
        self.background = MarineBackground(context)
        self.algues = ParallaxAlgues(self.buffer, context.width, context.height)
        
        self.meduses = [
            Meduse(context, 100, 300, 0.5),
            Meduse(context, 350, 150, 1.3),
            Meduse(context, 600, 250, 0.8)
        ]
        
        self.taquin = Taquin(context.width, context.height)

        # --- GESTION DU BOUTON D'AIDE (SVG) ---
        self.show_help = False
        self.btn_radius = 30
        self.btn_center = (context.width - 50, 50)
        
        try:
            # On charge les fichiers SVG générés par ton script assets
            # Notion vue dans le TP3/SVG pour la structure et TP2 pour le chargement
            self.help_idle = pygame.image.load("assets/help_idle.svg")
            self.help_active = pygame.image.load("assets/help_active.svg")
            
            # Redimensionnement "Smooth" pour garder la netteté vectorielle
            size = (self.btn_radius * 2, self.btn_radius * 2)
            self.help_idle = pygame.transform.smoothscale(self.help_idle, size)
            self.help_active = pygame.transform.smoothscale(self.help_active, size)
        except:
            print("Attention: Assets SVG introuvables. Lancez generate_assets.py d'abord.")
            # Création d'une surface vide par défaut si les fichiers manquent
            self.help_idle = pygame.Surface((1, 1))
            self.help_active = pygame.Surface((1, 1))

    def draw_help_button(self, screen):
        """Affiche l'icône SVG selon l'état du clic"""
        # On choisit l'image (normale ou cyan) selon l'état
        img = self.help_active if self.show_help else self.help_idle
        
        # On centre l'image sur les coordonnées btn_center
        rect = img.get_rect(center=self.btn_center)
        screen.blit(img, rect)
    
    def frame(self, time, etime, loops):
        # 1. GESTION DES EVENEMENTS (Logique TP4 / libgame)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                # Calcul de collision circulaire (Mathématiques TP3)
                dx = event.pos[0] - self.btn_center[0]
                dy = event.pos[1] - self.btn_center[1]
                if math.sqrt(dx**2 + dy**2) <= self.btn_radius:
                    self.show_help = True
                else:
                    self.taquin.click(event.pos)

            if event.type == pygame.MOUSEBUTTONUP:
                self.show_help = False

        # 2. DESSIN SUR LE BUFFER (La "source" du Taquin)
        real_screen = self.context.screen
        self.context.screen = self.buffer
        
        # Si on regarde l'aide ou si c'est gagné, l'animation s'active (time)
        # Sinon, on fige l'image pour le puzzle (0)
        current_time = time if (self.taquin.solved or self.show_help) else 0
        
        self.buffer.fill((8, 25, 55)) 
        self.background.update(current_time, etime, loops)
        self.algues.update(current_time, etime)
        for m in self.meduses:
            m.update(current_time, etime, loops)
            
        self.context.screen = real_screen

        # 3. RENDU FINAL A L'ECRAN
        self.context.screen.fill((0, 0, 0))

        if self.taquin.solved or self.show_help:
            # Mode "Vue complète"
            self.context.screen.blit(self.buffer, (0, 0))
        else:
            # Mode "Puzzle"
            self.taquin.draw(self.context.screen, self.buffer)
        
        # Affichage du bouton par-dessus tout
        if not self.taquin.solved:
            self.draw_help_button(self.context.screen)
        
        return True

def scene_init(context):
    context.scene = Scene(context)

def scene_frame(context, time, etime, loops):
    return context.scene.frame(time, etime, loops)