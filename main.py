import pygame

from settings import WIDTH, HEIGHT, FPS, bg, TILE
from level import Level
from player import Player

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("platformer (wip)")
clock = pygame.time.Clock()

lvl = Level()
p = Player(1 * TILE, 11 * TILE)
cam_x, cam_y = 0, 0

done = False
while not done:
    dt = clock.tick(FPS) / 1000.0
    if dt > 0.05:
        dt = 0.05

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            done = True
        elif e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
            done = True

    p.update(dt, pygame.key.get_pressed(), lvl)

    cam_x = p.rect.centerx - WIDTH // 2
    if cam_x < 0:
        cam_x = 0
    if cam_x > lvl.width - WIDTH:
        cam_x = lvl.width - WIDTH
    cam_y = 0

    screen.fill(bg)
    lvl.draw(screen, cam_x, cam_y)
    p.draw(screen, cam_x, cam_y)
    pygame.display.flip()

pygame.quit()