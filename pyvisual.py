
import pygame
import math
import colorsys
import random

pygame.init()

# FULL SCREEN
info = pygame.display.Info()
W, H = info.current_w, info.current_h

screen = pygame.display.set_mode((W, H), pygame.FULLSCREEN)
pygame.display.set_caption("Fractal Flame Explosion")

clock = pygame.time.Clock()

cx, cy = W // 2, H // 2

font = pygame.font.SysFont("consolas", 22, bold=True)
small = pygame.font.SysFont("consolas", 13)

random.seed(31)

stars = [
    (random.randrange(W), random.randrange(H), random.random()*2+0.5)
    for _ in range(180)
]

start = pygame.time.get_ticks()
running = True


def rainbow(v):
    return tuple(
        int(c * 255)
        for c in colorsys.hsv_to_rgb(v % 1, 0.88, 1)
    )


def branch(x, y, angle, length, depth, t, progress):

    if depth == 0 or length < 2 or progress <= 0:
        return

    length *= min(1, progress * 1.8)

    bend = math.sin(t*1.2 + depth*0.8) * 0.09

    a1 = angle + 0.42 + bend
    a2 = angle - 0.42 - bend

    ex = x + math.cos(angle) * length
    ey = y + math.sin(angle) * length

    col = rainbow(t*0.035 + depth*0.085 + angle*0.08)

    pygame.draw.line(
        screen, col,
        (int(x), int(y)),
        (int(ex), int(ey)),
        max(1, depth//2)
    )

    pygame.draw.circle(
        screen, col,
        (int(ex), int(ey)),
        max(1, depth//3)
    )

    if depth > 2:
        pygame.draw.circle(
            screen, (100, 170, 255),
            (int(ex), int(ey)),
            depth+2, 1
        )

    child_progress = progress * 0.95

    branch(ex, ey, a1, length*0.73, depth-1, t, child_progress)
    branch(ex, ey, a2, length*0.73, depth-1, t, child_progress)

