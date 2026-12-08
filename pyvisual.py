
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


def crystal(cx, cy, radius, sides, phase, col):

    pts = []

    for i in range(sides):

        a = i * math.tau / sides + phase

        r = radius * (
            0.78 + 0.22 * math.sin(i*2 + phase)
        )

        pts.append((
            int(cx + math.cos(a)*r),
            int(cy + math.sin(a)*r)
        ))

    if len(pts) >= 3:
        pygame.draw.polygon(screen, col, pts, 1)


while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

    t = (pygame.time.get_ticks()-start)/1000

    cycle = (t % 18)/18
    growth = min(1, cycle*3.5)

    screen.fill((3, 4, 17))

   
    for x, y, s in stars:

        pulse = 0.5 + 0.5*math.sin(t*2+s)

        col = (
            int(35+50*pulse),
            int(50+60*pulse),
            int(100+120*pulse)
        )

        pygame.draw.circle(
            screen, col,
            (x, y),
            max(1, int(s*pulse))
        )

  
    for i in range(8):

        a = i*math.tau/8+t*0.12

        branch(
            cx, cy, a,
            115*growth,
            8, t+i*0.1,
            growth+0.1
        )


    for layer in range(5):

        sides = 8+layer*4

        phase = t*0.16*(
            1 if layer % 2 else -1
        )

        radius = (35+layer*33)*growth

        col = rainbow(t*0.035+layer*0.15)

        crystal(
            cx, cy, radius,
            sides, phase, col
        )


    for i in range(16):

        a = i*math.tau/16+t*0.17

        r = (
            65+25*math.sin(t*2+i)
        )*growth

        x = cx+math.cos(a)*r
        y = cy+math.sin(a)*r

        col = rainbow(i/16+t*0.08)

        pygame.draw.circle(
            screen, col,
            (int(x), int(y)), 4
        )

        pygame.draw.circle(
            screen, (255, 255, 255),
            (int(x), int(y)), 1
        )

   
    for i in range(3):

        radius = int(
            (8+i*8)*(1+0.25*math.sin(t*3+i))
        )

        pygame.draw.circle(
            screen,
            rainbow(t*0.12+i*0.25),
            (cx, cy),
            radius, 1
        )


    title = font.render(
        "@sahib.cyber", True,
        (220, 230, 255)
    )

    subtitle = small.render(
        "RECURSIVE GEOMETRY / PYTHON",
        True, (100, 150, 220)
    )

    screen.blit(
        title,
        title.get_rect(center=(cx, H-85))
    )

    screen.blit(
        subtitle,
        subtitle.get_rect(center=(cx, H-55))
    )

    pygame.display.flip()

    clock.tick(30)


pygame.quit()

