import random
import sys

import pygame

W, H = 820, 600
BG = (245, 238, 230)
PANEL_BG = (255, 252, 247)
INK = (50, 45, 55)
SKIN = (240, 200, 165)

PALETTE = [
    (231, 76, 60), (230, 126, 34), (241, 196, 15), (46, 204, 113),
    (26, 188, 156), (52, 152, 219), (155, 89, 182), (236, 120, 170),
    (60, 60, 70), (250, 250, 250), (139, 90, 60),
]
HAIR_PALETTE = [
    (40, 30, 25), (100, 60, 30), (200, 150, 70), (240, 220, 140),
    (200, 60, 50), (90, 60, 160), (60, 140, 220), (236, 120, 170),
]

CATEGORIES = {
    "Hair":   (["Bald", "Short", "Long", "Bun", "Spiky"], HAIR_PALETTE),
    "Hat":    (["None", "Cap", "Beanie", "Crown"], PALETTE),
    "Top":    (["Tee", "Tank", "Hoodie"], PALETTE),
    "Bottom": (["Pants", "Shorts", "Skirt"], PALETTE),
    "Shoes":  (["Sneakers", "Boots"], PALETTE),
}

CX = 260


def shade(color, amount):
    return tuple(max(0, min(255, c + amount)) for c in color)


def draw_hair_back(s, style, col):
    if style == "Long":
        pygame.draw.rect(s, col, (CX - 50, 105, 100, 140), border_radius=40)


def draw_hair_front(s, style, col):
    if style == "Bald":
        return
    if style in ("Short", "Long", "Bun"):
        pygame.draw.ellipse(s, col, (CX - 46, 100, 92, 48))
        pygame.draw.polygon(s, col, [(CX - 46, 125), (CX - 20, 140), (CX + 10, 128),
                                     (CX + 30, 140), (CX + 46, 125), (CX + 46, 110),
                                     (CX - 46, 110)])
    if style == "Bun":
        pygame.draw.circle(s, col, (CX, 92), 18)
    if style == "Spiky":
        pts = [(CX - 44, 135)]
        for i in range(6):
            x = CX - 44 + i * 17.6
            pts += [(x + 4, 90), (x + 13, 125)]
        pts.append((CX + 44, 135))
        pygame.draw.polygon(s, col, pts)


def draw_hat(s, style, col):
    if style == "None":
        return
    dark = shade(col, -40)
    if style == "Cap":
        pygame.draw.ellipse(s, col, (CX - 46, 92, 92, 52))
        pygame.draw.rect(s, dark, (CX - 5, 122, 62, 9), border_radius=4)
    elif style == "Beanie":
        pygame.draw.ellipse(s, col, (CX - 46, 88, 92, 60))
        pygame.draw.rect(s, dark, (CX - 46, 123, 92, 16), border_radius=6)
        pygame.draw.circle(s, dark, (CX, 88), 9)
    elif style == "Crown":
        pts = [(CX - 34, 112), (CX - 34, 80), (CX - 17, 98), (CX, 76),
               (CX + 17, 98), (CX + 34, 80), (CX + 34, 112)]
        pygame.draw.polygon(s, col, pts)
        pygame.draw.polygon(s, dark, pts, 2)





if __name__ == "__main__":
    Game().run()