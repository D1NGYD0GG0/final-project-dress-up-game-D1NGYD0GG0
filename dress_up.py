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





if __name__ == "__main__":
    Game().run()