import math
import random
import pygame

from settings import WIDTH, HEIGHT, FPS, TILE, GRAVITY, MAX_FALL, MAX_SPEED, JUMP_SPEED, player_col
from level import Level
from player import Player
from fx import FX
from sound import Sounds

ACCEL = 220
FRICTION = 2600
COYOTE_TIME = 0.10
JUMP_BUFFER = 0.12
JUMP_CUT = 0.45

SKY_TOP = (22, 26, 44)
SKY_BOTTOM = (48, 52, 82)
HILL_FAR = (34, 39, 64)
STAR_COL = (150, 160, 190)
ONEWAY_COL = (120, 150, 175)
COIN_COL = (250, 210, 90)
SPIKE_COL = (210, 790, 100)
FLAG_COL = (120, 225, 165)
TEXT_COL = (230, 232, 240)
DIM_COL = (140, 148, 170)

class GameLevel(Level):
    def __init__(self):
        super().__init__()
        self.spawn = (TILE, 11 * TILE)
        self.goal = pygame.Rect(38 * TILE + 6, 12 * TILE, 20, 2 * TILE)

        self.oneways = [
            pygame.Rect(c * TILE, r * TILE, w * TILE, 8)
            for c, r, w in [(11, 11, 3), (24, 9, 4), (31, 11, 3)]
        ]

        coin_tiles = [
            (3, 11), (4, 11), (5, 11),
            (8, 9), (9, 9), (10, 9),
            (15, 11), (16, 11),
            (22, 11), (23, 11), (24, 11),
            (28, 9), (29, 9), (30, 9),
            (35, 11),
        ]

        self.coins = [
            pygame.Rect(c * TILE + 8, r * TILE + 9, 16, 16)
            for c, r in coin_tiles
        ]

        self.spikes = [
            pygame.Rect(c * TILE + 6, r * TILE + 16, TILE - 12, TILE - 16)
            for c, r in [(25, 13), (26, 13), (32, 13), (33, 13)]
        ]

        self.sky = pygame.Surface((WIDTH, HEIGHT))
        for y in range(HEIGHT):
            t = y / HEIGHT
            col = tuple(int(a + (b - a) * t) for a, b in zip(SKY_TOP, SKY_BOTTOM))
            pygame.draw.line(self.sky, col, (0, y), (WIDTH, y))

        rng = random.Random(7)
        self.stars = [
            (rng.randrange(0, 1400), rng.randrange(0, 260),
             rng.choice([1, 1, 1, 2]), rng.random() * 6.28)
            for _ in range(55)
        ]
    def draw_bg(self, surf, cam_x, t):
        surf.blit(self.sky, (0, 0))
        for sx, sy, size, phase in self.stars:
            x = (sx - cam_x * 0.08) % 1400
            if x > WIDTH:
                continue
            twinkle = 0.55 + 0.45 * math.sin(5 * 2 + phase)
            col = tuple(int(c * twinkle) for c in STAR_COL)
            pygame.draw.rect(surf, col, (int(x), sy, size, size))
        self._hills(surf, cam_x * 0.18, HEIGHT - 150, 42, 0.011, 0.0037, HILL_FAR)
        self._hills(surf, cam_x * 0.38, HEIGHT - 92, 30, 0.014, 0.0051, HILL_NEAR)

    def _hills(self, surf, offset, base_y, amp, f1, f2, col):
        pts = []
        for x in range(0, WIDTH + 8, 8):
            w = x + offset
            y = base_y + math.sin(w * f1) * amp + math.sin(w * f2 + 1.3) * (amp * 0.45)
            pts.append((x, int(y)))
        pts += [(WIDTH, HEIGHT), (0, HEIGHT)]
        pygame.draw.polygon(surf, col, pts)   