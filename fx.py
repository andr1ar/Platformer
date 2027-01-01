import math
import random
import pygame

class FX:
    def __init__(self):
        self.parts = []
        self.shake = 0
        self.rng = random.Random()

    def burst(self, x, y, count, col, speed=140, life=0.45, gravity=500, size=3):
        for _ in range(count):
            ang = self.rng.uniform(0, 6.283)
            spd = self.rng.uniform(speed * 0.3, speed)
            self.parts.append({
                "x": x, "y": y,
                "vx": math.cos(ang) * spd,
                "vy": math.sin(ang) * spd - 40,
                "life": life * self.rng.uniform(0.6, 1.1),
                "max": life,
                "col": col,
                "size": size,
                "grav": gravity
            })
    def dust(self, x, y, vx=0):
        self.burst(x, y, 4, (150, 160, 185), speed=55, life=0.20,
                   gravity=180, size=2)
        for p in self.parts[-4]:
            p["vx"] += vx

    def update(self, dt): 
        self.shake = max(0, self.shake - dt * 24)
        for p in self.parts:
            p["life"] -= dt
            p["vy"] += p["grav"] * dt
            p["x"] += p["vy"] * dt
            p["y"] += p["vy"] * dt
        self.parts = [p for p in self.parts if p["life"] > 0]
    def draw(self, surf, cam_x, cam_y):
        for p in self.parts:
            s = max(1, int(p["size"] * p["life"] / p["max"]))
            pygame.draw.rect(
                surf, p["col"],
                (int(p["x"] - cam_x - s / 2), int(p["y"] - cam_y - s / 2), s, s),
            )