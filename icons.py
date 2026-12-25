"""Pixel icons, 32x32, drawn on the old 16 colour palette (plus a few in-betweens).

usage: python icons.py README_DIR SITE_IMG_DIR     (needs Pillow)
"""

import math
import sys
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import NamedTuple

from PIL import Image, ImageDraw, ImageFont

type Draw = ImageDraw.ImageDraw
type Colour = str | tuple[int, int, int, int]

K, D, G, W = "#000000", "#808080", "#c0c0c0", "#ffffff"
RED, MAROON, YEL, OLIVE = "#ff0000", "#800000", "#ffff00", "#808000"
LIME, GREEN, CYAN, TEAL = "#00ff00", "#008000", "#00ffff", "#008080"
BLUE, NAVY, ORANGE = "#0000ff", "#000080", "#ff8000"
PURPLE, PLUM = "#800080", "#c060c0"


def new() -> tuple[Image.Image, Draw]:
    im = Image.new("RGBA", (32, 32))
    return im, ImageDraw.Draw(im)


def slab(
    d: Draw, x: int, y: int, w: int, h: int, deep: int, front: Colour, top: Colour, side: Colour
) -> None:
    """a box seen from the front left, with a black outline"""
    r, b = x + w - 1, y + h - 1
    d.polygon([(x, y), (x + deep, y - deep), (r + deep, y - deep), (r, y)], top, K)
    d.polygon([(r, y), (r + deep, y - deep), (r + deep, b - deep), (r, b)], side, K)
    d.rectangle([x, y, r, b], front, K)


def leds(d: Draw, x: int, y: int, colours: Sequence[Colour], step: int = 3) -> None:
    for i, c in enumerate(colours):
        d.rectangle([x + i * step, y, x + i * step + 1, y + 1], c)


def fortinet(d: Draw) -> None:
    slab(d, 1, 8, 26, 22, 4, RED, "#ff8080", MAROON)
    for row in range(4):
        y = 8 + row * 5 + (row > 0)
        d.line([2, y + 5, 25, y + 5], MAROON)
        for x in (9, 18) if row % 2 == 0 else (5, 13, 22):
            d.line([x, y + 1, x, y + 5], MAROON)
    d.line([2, 9, 8, 9], "#ff8080")
    for x, y in ((6, 15), (14, 15), (2, 20), (10, 20), (19, 20), (6, 25), (14, 25)):
        d.line([x, y, x + 3, y], "#ff8080")


def mikrotik(d: Draw) -> None:
    for x in (5, 24):
        d.rectangle([x, 3, x + 2, 18], D, K)
    slab(d, 1, 20, 27, 9, 3, W, W, G)
    d.rectangle([3, 22, 25, 26], D)
    for i in range(5):
        d.rectangle([4 + i * 4, 23, 6 + i * 4, 25], K)
        d.point([5 + i * 4, 23], LIME if i != 3 else YEL)
    d.rectangle([24, 23, 25, 24], CYAN)


def lancom(d: Draw) -> None:
    d.arc([10, 1, 19, 13], 180, 360, K)
    d.arc([11, 2, 18, 12], 180, 360, G)
    d.arc([12, 3, 17, 11], 180, 360, K)
    for x, c in ((10, K), (11, G), (12, K), (17, K), (18, G), (19, K)):
        d.line([x, 7, x, 10], c)
    slab(d, 1, 22, 27, 8, 3, BLUE, "#8080ff", NAVY)
    d.rectangle([7, 10, 22, 20], YEL, K)
    d.line([20, 12, 20, 19], OLIVE)
    d.line([9, 19, 21, 19], OLIVE)
    d.line([21, 11, 21, 19], OLIVE)
    d.rectangle([14, 13, 15, 14], K)
    d.line([14, 15, 14, 17], K)
    d.line([15, 15, 15, 17], K)
    leds(d, 4, 25, (LIME, LIME, YEL, LIME))
    d.line([18, 25, 24, 25], W)
    d.line([18, 27, 24, 27], NAVY)


def unifi(d: Draw) -> None:
    d.ellipse([2, 2, 29, 29], D, K)
    d.ellipse([3, 3, 28, 28], G)
    d.ellipse([3, 3, 26, 26], W)
    d.ellipse([9, 9, 22, 22], BLUE)
    d.ellipse([11, 11, 20, 20], W)


def cisco(d: Draw) -> None:
    for i in (2, 1, 0):
        y = 6 + i * 8
        slab(d, 1, y, 26, 8, 4, TEAL, CYAN if i == 0 else TEAL, "#004040")
        d.line([2, y + 1, 25, y + 1], "#40c0c0")
        for k in range(5):
            d.rectangle([3 + k * 3, y + 3, 4 + k * 3, y + 5], K)
        leds(d, 20, y + 3, (LIME, (YEL, LIME, LIME)[i]))


def aruba(d: Draw) -> None:
    # radio waves above a square access point
    for r in (13, 9, 5):
        d.arc([15 - r, 13 - r, 16 + r, 14 + r], 215, 325, K, 3)
        d.arc([16 - r, 14 - r, 15 + r, 13 + r], 217, 323, ORANGE)
    slab(d, 2, 17, 25, 13, 3, W, W, G)
    d.rectangle([3, 26, 25, 28], ORANGE)
    d.line([3, 25, 25, 25], G)
    leds(d, 5, 20, (LIME, LIME, YEL))


def alcatel(d: Draw) -> None:
    # desk telephone
    d.polygon([(7, 13), (24, 13), (29, 24), (29, 29), (2, 29), (2, 24)], PURPLE, K)
    d.line([8, 14, 23, 14], PLUM)
    d.line([7, 15, 3, 24], PLUM)
    d.line([3, 26, 28, 26], "#400040")
    d.polygon(
        [(5, 4), (26, 4), (30, 8), (30, 13), (23, 13), (22, 9), (9, 9), (8, 13), (1, 13), (1, 8)],
        PURPLE,
        K,
    )
    d.line([6, 5, 25, 5], PLUM)
    d.line([5, 6, 3, 8], PLUM)
    d.ellipse([9, 13, 22, 25], W, K)
    for x, y in ((15, 15), (18, 16), (20, 18), (18, 22), (15, 23), (12, 22), (10, 19), (11, 16)):
        d.rectangle([x, y, x + 1, y + 1], K)
    d.rectangle([15, 18, 16, 20], PURPLE)


def innovaphone(d: Draw) -> None:
    # IP phone: handset on the left, display and keys on the right
    d.polygon([(5, 6), (28, 6), (30, 29), (3, 29)], "#404040", K)
    d.line([12, 7, 27, 7], D)
    d.rectangle([12, 9, 26, 16], "#80ffc0", K)
    d.line([14, 11, 21, 11], GREEN)
    d.line([14, 13, 24, 13], GREEN)
    for r in range(3):
        for c in range(4):
            d.rectangle(
                [13 + c * 4, 19 + r * 3, 14 + c * 4, 20 + r * 3],
                W if c < 3 else LIME if r == 0 else G,
            )
    d.rectangle([2, 3, 9, 10], D, K)
    d.rectangle([2, 22, 9, 29], D, K)
    d.rectangle([3, 9, 7, 23], D, K)
    d.line([4, 5, 4, 27], G)
    d.line([4, 9, 6, 9], D)
    d.rectangle([5, 8, 6, 24], D)


def proxmox(d: Draw) -> None:
    slab(d, 1, 22, 27, 8, 3, D, G, "#404040")
    leds(d, 4, 25, (LIME, LIME, ORANGE))
    d.line([16, 25, 25, 25], K)
    d.line([16, 27, 25, 27], K)
    d.polygon([(6, 1), (12, 1), (25, 19), (19, 19)], G, K)
    d.polygon([(8, 2), (11, 2), (22, 17), (19, 17)], W)
    d.polygon([(19, 1), (25, 1), (12, 19), (6, 19)], ORANGE, K)
    d.line([20, 2, 8, 18], "#ffc080")


def vmware(d: Draw) -> None:
    for x, y, bar in ((1, 2, D), (6, 8, NAVY), (11, 14, GREEN)):
        d.rectangle([x, y, x + 19, y + 15], G, K)
        d.line([x + 1, y + 1, x + 18, y + 1], W)
        d.rectangle([x + 2, y + 2, x + 17, y + 4], bar)
        d.point([x + 16, y + 3], W)
        d.point([x + 14, y + 3], W)
        d.rectangle([x + 2, y + 6, x + 17, y + 13], W)
    d.line([15, 22, 18, 25, 15, 28][:4], K)
    d.line([18, 24, 16, 26], K)
    d.line([21, 26, 24, 26], K)


def hyperv(d: Draw) -> None:
    d.polygon([(2, 3), (5, 0), (30, 0), (27, 3)], W, K)
    d.polygon([(27, 3), (30, 0), (30, 20), (27, 23)], D, K)
    d.rectangle([2, 3, 27, 23], G, K)
    d.rectangle([5, 6, 24, 20], BLUE, K)
    for x in (9, 18):
        d.rectangle([x, 9, x + 1, 11], W)
    d.line([11, 15, 17, 15], W)
    d.point([(10, 16), (9, 17), (18, 16), (19, 17)], W)
    d.point([24, 22], LIME)
    d.rectangle([11, 24, 18, 26], D, K)
    d.rectangle([6, 27, 23, 30], G, K)
    d.line([7, 28, 22, 28], W)


def homelab(d: Draw) -> None:
    slab(d, 3, 5, 21, 26, 4, D, G, "#404040")
    for i, c in enumerate((G, G, TEAL, MAROON)):
        y = 7 + i * 5
        d.rectangle([5, y, 21, y + 3], c)
        d.line([5, y, 21, y], W if c == G else {TEAL: CYAN, MAROON: RED}[c])
        d.line([5, y + 4, 21, y + 4], K)
        if i < 2:
            for x in (8, 12):
                d.line([x, y + 1, x, y + 3], D)
        else:
            d.line([7, y + 2, 13, y + 2], K)
        d.point([(17, y + 2)], LIME)
        d.point([(19, y + 2)], YEL if i % 2 else LIME)
    d.rectangle([5, 27, 21, 29], K)


def reversing(d: Draw) -> None:
    for i in range(5):
        p = 5 + i * 4
        d.line([p, 2, p, 25], OLIVE)
        d.line([1, p + 1, 26, p + 1], OLIVE)
    d.rectangle([3, 4, 23, 24], "#404040", K)
    d.line([4, 5, 22, 5], D)
    d.line([4, 5, 4, 23], D)
    d.ellipse([6, 7, 7, 8], G)
    d.line([25, 25, 30, 30], K, 4)
    d.line([25, 25, 29, 29], RED, 2)
    d.ellipse([9, 9, 26, 26], G, K)
    d.ellipse([11, 11, 24, 24], W, K)
    # 1 0 / 0 1 under the glass
    for x, y, one in ((14, 13, 1), (18, 13, 0), (14, 18, 0), (19, 18, 1)):
        if one:
            d.line([x + 1, y, x + 1, y + 3], GREEN)
        else:
            d.rectangle([x, y, x + 2, y + 3], None, GREEN)


def cog(d: Draw, cx: float, cy: float, r: float, teeth: int, fill: Colour) -> None:
    for grow, colour in ((1, K), (0, fill)):
        for i in range(teeth):
            a = 2 * math.pi * i / teeth
            x, y = math.cos(a), math.sin(a)
            t = r * 0.17 + grow
            d.polygon(
                [
                    (cx + x * (r + grow) - y * t, cy + y * (r + grow) + x * t),
                    (cx + x * (r + grow) + y * t, cy + y * (r + grow) - x * t),
                    (cx + y * t, cy - x * t),
                    (cx - y * t, cy + x * t),
                ],
                colour,
            )
        q = r * 0.7 + grow
        d.ellipse([cx - q, cy - q, cx + q, cy + q], colour)
    q = r * 0.3
    d.ellipse([cx - q, cy - q, cx + q, cy + q], (0, 0, 0, 0), K)


def automation(d: Draw) -> None:
    cog(d, 11.5, 19.5, 11, 8, YEL)
    cog(d, 24, 7, 6.5, 6, G)


def fedora(d: Draw) -> None:
    d.polygon(
        [
            (0, 19),
            (3, 18),
            (28, 18),
            (31, 19),
            (31, 21),
            (27, 24),
            (20, 26),
            (11, 26),
            (4, 24),
            (0, 21),
        ],
        BLUE,
        K,
    )
    d.line([4, 23, 11, 25, 20, 25, 27, 23], NAVY)
    d.polygon(
        [
            (6, 20),
            (8, 8),
            (11, 5),
            (15, 7),
            (17, 7),
            (21, 5),
            (24, 8),
            (26, 20),
            (20, 22),
            (12, 22),
        ],
        BLUE,
        K,
    )
    d.line([9, 10, 11, 7], "#8080ff")
    d.line([9, 11, 9, 14], "#8080ff")
    d.line([15, 8, 14, 12], NAVY)
    d.line([22, 8, 24, 15], NAVY)
    d.line([23, 8, 24, 13], NAVY)
    d.polygon([(7, 16), (13, 18), (19, 18), (25, 16), (26, 20), (20, 22), (12, 22), (6, 20)], K)


def house(d: Draw) -> None:
    d.rectangle([21, 4, 24, 12], MAROON, K)
    d.polygon([(16, 3), (2, 16), (30, 16)], RED, K)
    d.line([15, 6, 7, 14], "#ff8080")
    d.rectangle([6, 16, 26, 28], "#ffffc0", K)
    d.rectangle([9, 19, 14, 23], CYAN, K)
    d.rectangle([18, 19, 23, 28], OLIVE, K)
    d.point((21, 24), YEL)
    d.line([1, 29, 30, 29], GREEN, 2)


def folder(d: Draw) -> None:
    d.polygon([(2, 8), (4, 6), (12, 6), (14, 9), (27, 9), (27, 26), (2, 26)], OLIVE, K)
    d.rectangle([6, 4, 23, 16], W, K)
    for y in (7, 10):
        d.line([9, y, 20, y], D)
    d.polygon([(2, 26), (6, 13), (30, 13), (27, 26)], YEL, K)
    d.line([7, 14, 28, 14], "#ffffc0")


def globe(d: Draw) -> None:
    d.ellipse([3, 3, 28, 28], BLUE, K)
    d.polygon([(8, 7), (14, 5), (17, 8), (14, 12), (12, 17), (7, 14), (5, 12)], LIME)
    d.polygon([(18, 14), (25, 12), (26, 17), (22, 24), (18, 22), (16, 17)], LIME)
    d.polygon([(8, 20), (13, 21), (13, 25), (10, 24)], GREEN)
    d.line([9, 7, 12, 6], W)
    d.arc([3, 3, 28, 28], 20, 80, NAVY, 2)
    d.ellipse([3, 3, 28, 28], None, K)


def gamepad(d: Draw) -> None:
    d.line([16, 11, 16, 7, 24, 7, 24, 2], K, 2)
    d.rounded_rectangle([1, 11, 30, 26], 6, G, K)
    d.line([6, 12, 25, 12], W)
    d.line([6, 25, 25, 25], D)
    d.rectangle([8, 15, 10, 22], K)
    d.rectangle([5, 17, 13, 20], K)
    d.ellipse([18, 18, 22, 22], RED, K)
    d.ellipse([24, 15, 28, 19], RED, K)


def nas(d: Draw) -> None:
    slab(d, 2, 9, 23, 20, 5, "#404040", D, K)
    for x in (4, 9, 14, 19):
        d.rectangle([x, 12, x + 3, 25], D, K)
        d.line([x + 1, 14, x + 1, 23], G)
        d.point((x + 1, 27), LIME)


def router(d: Draw) -> None:
    slab(d, 1, 16, 26, 10, 4, "#404040", D, K)
    for i in range(8):
        x = 3 + i % 4 * 4
        y = 18 + i // 4 * 3
        d.rectangle([x, y, x + 2, y + 1], YEL if i == 5 else G)
    d.rectangle([20, 18, 24, 22], K, G)
    leds(d, 6, 13, [LIME, LIME, CYAN], 5)


def computer(d: Draw) -> None:
    slab(d, 1, 5, 17, 14, 3, G, W, D)
    d.rectangle([3, 7, 15, 16], NAVY, K)
    d.line([5, 9, 9, 9], LIME)
    d.line([5, 11, 12, 11], LIME)
    d.line([5, 13, 7, 13], LIME)
    d.rectangle([7, 20, 13, 22], D, K)
    slab(d, 21, 8, 7, 19, 3, G, W, D)
    d.line([23, 11, 26, 11], K)
    d.point((24, 23), LIME)
    d.rectangle([1, 24, 18, 28], G, K)
    d.line([3, 26, 16, 26], D)


def construction(d: Draw) -> None:
    d.polygon([(16, 1), (31, 16), (16, 31), (1, 16)], YEL, K)
    d.polygon([(16, 4), (28, 16), (16, 28), (4, 16)], None, K)
    d.ellipse([15, 8, 18, 11], K)
    d.line([16, 12, 13, 18], K, 3)
    d.line([13, 18, 16, 22], K, 2)
    d.line([12, 18, 9, 22], K, 2)
    d.line([15, 13, 20, 17], K, 2)
    d.line([18, 13, 22, 21], OLIVE)
    d.polygon([(20, 22), (22, 19), (25, 22)], K)


class Icon(NamedTuple):
    name: str
    draw: Callable[[Draw], None]
    label: str


# grouped, and A to Z inside each group
ICONS = [
    # network
    Icon("aruba", aruba, "Aruba"),
    Icon("cisco", cisco, "Cisco"),
    Icon("fortinet", fortinet, "Fortinet"),
    Icon("lancom", lancom, "LANCOM\nSystems"),
    Icon("mikrotik", mikrotik, "MikroTik"),
    Icon("unifi", unifi, "Ubiquiti\nUniFi"),
    # phones
    Icon("alcatel", alcatel, "Alcatel-Lucent\nEnterprise"),
    Icon("innovaphone", innovaphone, "innovaphone"),
    # virtual machines
    Icon("hyperv", hyperv, "Microsoft\nHyper-V"),
    Icon("proxmox", proxmox, "Proxmox VE"),
    Icon("vmware", vmware, "VMware"),
    # at home
    Icon("automation", automation, "Automation"),
    Icon("fedora", fedora, "Fedora Linux"),
    Icon("homelab", homelab, "Homelab"),
    Icon("reversing", reversing, "Reverse\nengineering"),
]

# only for the homepage
SITE_ICONS = [
    Icon("house", house, "About"),
    Icon("folder", folder, "Projects"),
    Icon("globe", globe, "GitHub"),
    Icon("gamepad", gamepad, "assaultcube-internal-linux"),
    Icon("nas", nas, "NAS"),
    Icon("router", router, "RB5009"),
    Icon("computer", computer, "Computer"),
    Icon("construction", construction, "Work in progress"),
]


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(
        f"/usr/share/fonts/truetype/liberation/Liberation{name}.ttf",
        size,
        layout_engine=ImageFont.Layout.BASIC,
    )


def poster(ink: Colour, paper: Colour) -> Image.Image:
    """the whole README picture: name on top, 5 x 3 icons, one piece"""
    col = 84
    im = Image.new("RGBA", (col * 5, 252), paper)
    d = ImageDraw.Draw(im)
    d.fontmode = "1"
    d.text((col * 5 // 2, 18), "cl4nk-er", ink, font("Serif-Bold", 32), "mm")
    for i, icon in enumerate(ICONS):
        x, y = i % 5 * col, 46 + i // 5 * 68
        pic, pd = new()
        icon.draw(pd)
        im.alpha_composite(pic, (x + (col - 32) // 2, y))
        for n, line in enumerate(icon.label.split("\n")):
            d.text((x + col // 2, y + 42 + n * 11), line, ink, font("Sans-Regular", 11), "mm")
    return im.resize((im.width * 4, im.height * 4), Image.Resampling.NEAREST)


# T568B, pin 1 to 8. The striped wires have white as second colour.
BROWN = "#804000"
T568B = [
    (ORANGE, W),
    (ORANGE, ORANGE),
    (GREEN, W),
    (BLUE, BLUE),
    (BLUE, W),
    (GREEN, GREEN),
    (BROWN, W),
    (BROWN, BROWN),
]


def rj45(d: Draw) -> None:
    d.polygon([(15, 3), (18, 3), (22, 5), (22, 8), (18, 10), (15, 10)], D, K)  # boot
    d.line([19, 5, 19, 8], K)
    d.rectangle([0, 1, 15, 12], "#d8ecec", K)  # clear body
    for i, (colour, stripe) in enumerate(reversed(T568B)):  # contacts up, so pin 1 is at the bottom
        for x in range(6, 15):
            d.point((x, 3 + i), stripe if x % 4 < 2 else colour)
        d.line([1, 3 + i, 5, 3 + i], "#ffd040" if i % 2 else "#c09000")  # gold contact


def db9(d: Draw) -> None:
    d.polygon([(8, 1), (15, 1), (20, 4), (20, 9), (15, 12), (8, 12)], "#80c0ff", K)  # hood
    d.line([9, 2, 15, 2], W)
    for y in (1, 11):
        d.rectangle([3, y, 7, y + 1], D)  # thumb screws
        d.line([3, y, 3, y + 1], K)
    d.rectangle([0, 3, 6, 10], G, K)  # metal shell
    d.line([1, 4, 5, 4], W)
    for y in (6, 8):
        d.point([(2, y), (4, y)], K)
    d.rectangle([6, 0, 8, 13], G, K)


def console_cable() -> Image.Image:
    """DB9 on the left, RJ45 on the right"""
    im = Image.new("RGBA", (74, 14))
    d = ImageDraw.Draw(im)
    rj45(d)
    im = im.transpose(Image.Transpose.ROTATE_180)
    d = ImageDraw.Draw(im)
    d.rectangle([12, 5, 51, 8], "#80c0ff", K)
    d.line([12, 6, 50, 6], W)
    db9(d)
    return im


def wallpaper() -> Image.Image:
    """background tile: traces on a circuit board, tiles in both directions"""
    im = Image.new("RGB", (64, 64), TEAL)
    d = ImageDraw.Draw(im)
    trace = "#007474"
    d.line([0, 12, 20, 12, 28, 20, 28, 44, 36, 52, 63, 52], trace)
    d.line([63, 12, 63, 12], trace)
    d.line([0, 52, 10, 52, 14, 56, 14, 63], trace)
    d.line([14, 0, 14, 5], trace)
    d.line([44, 0, 44, 24, 52, 32, 63, 32], trace)
    d.line([0, 32, 12, 32], trace)
    d.line([44, 58, 44, 63], trace)
    for x, y in ((14, 6), (13, 32), (44, 57)):
        d.ellipse([x - 2, y - 2, x + 2, y + 2], TEAL, trace)
    return im


def badge(icon: Icon, lines: Sequence[str]) -> Image.Image:
    """a classic 88x31 button"""
    im = Image.new("RGBA", (88, 31), G)
    d = ImageDraw.Draw(im)
    d.fontmode = "1"
    d.line([0, 30, 0, 0, 87, 0], W)
    d.line([0, 30, 87, 30, 87, 0], K)
    d.line([1, 29, 86, 29, 86, 1], D)
    pic, pd = new()
    icon.draw(pd)
    im.alpha_composite(pic.crop((0, 2, 32, 29)), (2, 2))
    for i, line in enumerate(lines):
        d.text((60, 10 + i * 11), line, K, font("Sans-Regular", 10), "mm")
    return im


def main() -> None:
    readme, site = map(Path, sys.argv[1:])
    poster("#000000", "#ffffff").save(readme / "light.png", optimize=True)
    poster("#ffffff", "#0d1117").save(readme / "dark.png", optimize=True)
    console_cable().save(site / "console-cable.png", optimize=True)
    wallpaper().save(site / "wallpaper.png", optimize=True)
    badge(Icon("", fedora, ""), ["Made on", "Fedora"]).save(
        site / "made-on-fedora.png", optimize=True
    )
    for icon in ICONS + SITE_ICONS:
        pic, pd = new()
        icon.draw(pd)
        pic.save(site / f"{icon.name}.png", optimize=True)


if __name__ == "__main__":
    main()
