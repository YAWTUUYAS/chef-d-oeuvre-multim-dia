import pygame
import random

class Taquin:
    def __init__(self, width, height):
        self.w, self.h = width, height
        self.tw, self.th = width // 3, height // 3
        self.board = list(range(9)) 
        self.empty_tile = 0 # Case vide en haut à gauche
        self.solved = False

        self.sound_move = pygame.mixer.Sound("assets/sounds/move.wav")
        self.sound_success = pygame.mixer.Sound("assets/sounds/success.wav")
        self.success_played = False

        self.shuffle()

    def shuffle(self):
        for _ in range(100):
            empty_idx = self.board.index(self.empty_tile)
            moves = self.get_moves(empty_idx)
            m = random.choice(moves)
            self.board[empty_idx], self.board[m] = self.board[m], self.board[empty_idx]
        if self.board == list(range(9)): self.shuffle()

    def get_moves(self, i):
        moves = []
        if i % 3 > 0: moves.append(i - 1)
        if i % 3 < 2: moves.append(i + 1)
        if i >= 3:    moves.append(i - 3)
        if i < 6:     moves.append(i + 3)
        return moves

    def click(self, pos):
        if self.solved: return
        col, row = pos[0] // self.tw, pos[1] // self.th
        clicked_idx = int(row * 3 + col)
        if 0 <= clicked_idx <= 8:
            empty_idx = self.board.index(self.empty_tile)
            if clicked_idx in self.get_moves(empty_idx):
                self.board[empty_idx], self.board[clicked_idx] = self.board[clicked_idx], self.board[empty_idx]
                self.sound_move.play()
                if self.board == [0, 1, 2, 3, 4, 5, 6, 7, 8]:
                    self.solved = True

                    if not self.success_played:
                        self.sound_success.play()
                        self.success_played = True

    def draw(self, screen, buffer):
        for i in range(9):
            val = self.board[i]
            if val == self.empty_tile: continue 
            dx, dy = (i % 3) * self.tw, (i // 3) * self.th
            sx, sy = (val % 3) * self.tw, (val // 3) * self.th
            screen.blit(buffer, (dx, dy), (sx, sy, self.tw, self.th))
            pygame.draw.rect(screen, (255, 255, 255), (dx, dy, self.tw, self.th), 1)

    def draw_guide(self, screen, buffer):
        guide_w = 160
        guide_h = 120
        # On dessine un fond noir derrière la miniature pour la faire ressortir
        pos_x, pos_y = screen.get_width() - guide_w - 20, screen.get_height() - guide_h - 20
        pygame.draw.rect(screen, (255, 255, 255), (pos_x - 2, pos_y - 2, guide_w + 4, guide_h + 4), 2)
        # Redimensionnement de l'image complète
        small_guide = pygame.transform.smoothscale(buffer, (guide_w, guide_h))
        screen.blit(small_guide, (pos_x, pos_y))