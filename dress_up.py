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


def draw_top(s, style, col):
    dark = shade(col, -40)
    if style == "Tee":
        pygame.draw.rect(s, col, (CX - 42, 198, 84, 98), border_radius=8)
        pygame.draw.rect(s, col, (CX - 64, 198, 26, 44), border_radius=8)
        pygame.draw.rect(s, col, (CX + 38, 198, 26, 44), border_radius=8)
    elif style == "Tank":
        pygame.draw.rect(s, col, (CX - 36, 205, 72, 91), border_radius=8)
        pygame.draw.rect(s, col, (CX - 30, 198, 12, 14))
        pygame.draw.rect(s, col, (CX + 18, 198, 12, 14))
    elif style == "Hoodie":
        pygame.draw.ellipse(s, dark, (CX - 32, 190, 64, 26))
        pygame.draw.rect(s, col, (CX - 44, 200, 88, 104), border_radius=8)
        pygame.draw.rect(s, col, (CX - 66, 200, 24, 118), border_radius=10)
        pygame.draw.rect(s, col, (CX + 42, 200, 24, 118), border_radius=10)
        pygame.draw.rect(s, dark, (CX - 26, 262, 52, 24), 2, border_radius=6)


def draw_bottom(s, style, col):
    dark = shade(col, -40)
    if style == "Pants":
        pygame.draw.rect(s, col, (CX - 40, 290, 38, 162))
        pygame.draw.rect(s, col, (CX + 2, 290, 38, 162))
        pygame.draw.rect(s, dark, (CX - 40, 290, 80, 12))
    elif style == "Shorts":
        pygame.draw.rect(s, col, (CX - 40, 290, 38, 80), border_radius=4)
        pygame.draw.rect(s, col, (CX + 2, 290, 38, 80), border_radius=4)
        pygame.draw.rect(s, dark, (CX - 40, 290, 80, 12))
    elif style == "Skirt":
        pygame.draw.polygon(s, col, [(CX - 40, 290), (CX + 40, 290),
                                     (CX + 62, 390), (CX - 62, 390)])
        pygame.draw.rect(s, dark, (CX - 40, 290, 80, 12))


def draw_shoes(s, style, col):
    dark = shade(col, -50)
    if style == "Sneakers":
        for x in (CX - 50, CX + 2):
            pygame.draw.rect(s, col, (x, 446, 48, 22), border_radius=10)
            pygame.draw.rect(s, (250, 250, 250), (x, 462, 48, 8), border_radius=4)
    elif style == "Boots":
        for x in (CX - 42, CX + 4):
            pygame.draw.rect(s, col, (x, 408, 38, 62), border_radius=6)
            pygame.draw.rect(s, dark, (x, 408, 38, 10))
            pygame.draw.rect(s, dark, (x - 6, 456, 50, 14), border_radius=6)


def draw_character(s, look):
    """look: {category: (style_name, color)}"""
    pygame.draw.rect(s, SKIN, (CX - 8, 180, 16, 24))
    pygame.draw.rect(s, SKIN, (CX - 40, 198, 80, 100), border_radius=8)
    pygame.draw.rect(s, SKIN, (CX - 60, 200, 20, 110), border_radius=8)
    pygame.draw.rect(s, SKIN, (CX + 40, 200, 20, 110), border_radius=8)
    pygame.draw.rect(s, SKIN, (CX - 38, 290, 36, 165))
    pygame.draw.rect(s, SKIN, (CX + 2, 290, 36, 165))
    pygame.draw.rect(s, (200, 170, 140), (CX - 38, 290, 76, 12))

    draw_hair_back(s, *look["Hair"])
    pygame.draw.circle(s, SKIN, (CX, 150), 42)
    pygame.draw.circle(s, INK, (CX - 15, 152), 4)
    pygame.draw.circle(s, INK, (CX + 15, 152), 4)
    pygame.draw.arc(s, INK, (CX - 14, 158, 28, 18), 3.4, 6.0, 2)
    draw_hair_front(s, *look["Hair"])

    draw_bottom(s, *look["Bottom"])
    draw_shoes(s, *look["Shoes"])
    draw_top(s, *look["Top"])
    draw_hat(s, *look["Hat"])





if __name__ == "__main__":
    Game().run()