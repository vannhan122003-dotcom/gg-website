"""Colour the handout diagrams stage by stage (lines and labels untouched), add the lesson title -> preview/pd-*.jpg"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import cv2
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, "..", "preview")
RED, ORANGE, AMBER, GREEN, TEAL, BLUE, PURPLE, BROWN, PINK = (214,69,65), (230,126,34), (201,146,10), (46,150,80), (20,140,140), (36,104,200), (126,80,175), (150,96,55), (205,70,130)
# name: (title, pixels cut from the top, [(x0, y0, x1, y1, colour) in source pixels])
SPEC = {
 "oj": ("How orange juice is produced", 0, []),     # already in colour
 "brick": ("How bricks are made", 0, [(0,0,190,200,AMBER), (190,0,400,200,BROWN), (400,0,567,222,RED), (400,222,567,350,ORANGE),
            (0,215,140,350,BLUE), (140,215,235,350,RED), (235,215,400,350,ORANGE), (130,350,300,468,GREEN), (300,350,567,468,TEAL)]),
 "sugar": ("How sugar is produced from sugar cane", 40, [(280,40,750,310,GREEN), (200,310,810,575,AMBER), (240,575,740,900,TEAL), (740,740,1010,940,BLUE),
            (740,900,1010,1244,RED), (420,940,740,1244,PURPLE), (0,740,240,1244,ORANGE), (240,900,420,1244,PURPLE)]),
 "noodles": ("How instant noodles are made", 72, [(0,72,340,160,BLUE), (0,160,165,320,TEAL), (165,160,285,320,AMBER), (285,160,375,320,ORANGE),
            (375,160,465,320,PURPLE), (465,160,637,285,RED), (370,285,637,345,GREEN), (370,345,637,503,PINK)]),
 "mosquito": ("The life cycle of a mosquito", 0, [(0,0,310,155,AMBER), (0,155,200,327,BROWN), (200,155,420,327,GREEN), (420,155,627,327,PURPLE), (310,0,627,155,BLUE)]),
 "plastic": ("How plastic bottles are recycled", 35, [(0,35,220,265,BLUE), (220,35,450,200,GREEN), (450,35,690,240,ORANGE), (450,240,690,420,PURPLE),
            (450,420,690,731,TEAL), (250,520,450,731,PINK), (0,620,250,731,RED), (0,440,250,620,AMBER), (0,265,250,440,GREEN)]),
}
def colour(a, c):
    """a: greyscale 0..1 block; grey shading becomes the colour, enclosed white shapes get a pale wash."""
    c = np.array(c) / 255
    dark = c * .28
    rgb = np.empty(a.shape + (3,))
    for k in range(3):
        rgb[..., k] = np.interp(a, [0, .25, .62, 1], [.05, dark[k], c[k], 1])
    n, lab = cv2.connectedComponents((a > .86).astype(np.uint8), connectivity=4)
    n -= 1
    if n:
        edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) | {0}
        size = np.bincount(lab.ravel())
        inside = [i for i in range(1, n + 1) if i not in edge and 250 < size[i] < a.size * .35]
        rgb[np.isin(lab, inside)] = 1 - (1 - c) * .26
    return rgb
for name, (title, top, parts) in SPEC.items():
    im = Image.open(os.path.join(D, f"src_{name}.png")).convert("RGB")
    f = 1200 / im.width
    big = im.resize((1200, round(im.height * f)), Image.LANCZOS)
    if parts:
        g = np.asarray(big.convert("L"), float) / 255
        out = np.repeat(g[..., None], 3, axis=2)
        for x0, y0, x1, y1, c in parts:
            s = (slice(int(y0 * f), int(y1 * f)), slice(int(x0 * f), int(x1 * f)))
            out[s] = colour(g[s], c)
        big = Image.fromarray((out * 255).astype(np.uint8))
    big = big.crop((0, int(top * f), 1200, big.height))
    page = Image.new("RGB", (1200, big.height + 90), "white"); page.paste(big, (0, 90))
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 44)
    ImageDraw.Draw(page).text((600, 46), title, font=font, fill=(15, 77, 63), anchor="mm")
    path = os.path.join(OUT, f"pd-{name}.jpg")
    for q in (86, 80, 72, 64, 56):
        page.save(path, quality=q, optimize=True, progressive=True)
        if os.path.getsize(path) <= 200_000: break
    print(name, page.size, os.path.getsize(path) // 1000, "KB")
