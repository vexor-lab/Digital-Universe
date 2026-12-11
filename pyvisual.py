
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

