import pygame
from settings import TILE, block_col, block_edge

PLATFORMS = [
    (0, 14, 14, 3),   # left ground
    (18, 14, 22, 3),  # right ground
    (2, 12, 3, 1),    # step on left
    (7, 10, 4, 1),    # next ledge up
    (21, 12, 4, 1),   # step on right
    (27, 10, 4, 1),   # higher ledge
    (34, 12, 3, 1),   # near the end
]

WORLD_W = 40 * TILE
WORLD_H = 17 * TILE


class Level:
    def __init__(self, platforms=PLATFORMS):
        self.width = WORLD_W
        self.height = WORLD_H
        self.blocks = []

        for x, y, w, h in platforms:
            self.blocks.append(
                pygame.Rect(x * TILE, y * TILE, w * TILE, h * TILE)
            )

    def draw(self, surf, cam_x, cam_y):
        for b in self.blocks:
            r = b.move(-cam_x, -cam_y)
            if r.right < 0 or r.left > surf.get_width():
                continue
            pygame.draw.rect(surf, block_col, r)
            pygame.draw.rect(surf, block_edge, r, 1)