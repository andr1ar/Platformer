import pygame
from settings import GRAVITY, MAX_FALL, MOVE_SPEED, JUMP_SPEED, player_col


class Player:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 22, 30)
        self.vx = 0
        self.vy = 0
        self.grounded = False
        self.dir = 1 # 1 is right, -1 is left

    def update(self, dt, keys, lvl):
        left = keys[pygame.K_LEFT] or keys[pygame.K_a]
        right = keys[pygame.K_RIGHT] or keys[pygame.K_d]

        if left and not right:
            self.vx = -MOVE_SPEED
            self.dir = -1
        elif right and not left:
            self.vx = MOVE_SPEED
            self.dir = 1
        else:
            self.vx = 0
        if (keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]) and self.grounded:
            self.vy = JUMP_SPEED
            self.grounded = False

        self.vy += GRAVITY * dt
        if self.vy > MAX_FALL:
            self.vy = MAX_FALL

        self.rect.x += int(self.vx * dt)
        for b in lvl.blocks:
            if self.rect.colliderect(b):
                if self.vx > 0:
                    self.rect.right = b.left
                if self.vx < 0:
                    self.rect.left = b.right
                self.vx = 0

        self.rect.y += int(self.vy * dt)
        self.grounded = False
        for b in lvl.blocks:
            if self.rect.colliderect(b):
                if  self.vy > 0:
                    self.rect.bottom = b.top
                    self.grounded = True
                else:
                    self.rect.top = b.bottom
                self.vy = 0
    def draw(self, surf, cam_x, cam_y):
        r = self.rect.move(-cam_x, -cam_y)
        pygame.draw.rect(surf, player_col, r)

        if self.dir > 0:
            pygame.draw.rect(surf, (30, 30, 40), (r.right - 7, r.top + 8, 4, 4))
        else:
            pygame.draw.rect(surf, (30, 30, 40), (r.left + 3, r.top + 8, 4, 4))
