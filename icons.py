"""Pixel icons, 32x32, drawn on the old 16 colour palette (plus a few in-betweens).

usage: python icons.py README_DIR SITE_IMG_DIR     (needs Pillow)
"""
import math
import sys

from PIL import Image, ImageDraw, ImageFont

K, D, G, W = "#000000", "#808080", "#c0c0c0", "#ffffff"
RED, MAROON, YEL, OLIVE = "#ff0000", "#800000", "#ffff00", "#808000"
LIME, GREEN, CYAN, TEAL = "#00ff00", "#008000", "#00ffff", "#008080"
BLUE, NAVY, ORANGE = "#0000ff", "#000080", "#ff8000"
PURPLE, PLUM = "#800080", "#c060c0"


def new():
    im = Image.new("RGBA", (32, 32))
    return im, ImageDraw.Draw(im)


def slab(d, x, y, w, h, deep, front, top, side):
    """a box seen from the front left, with a black outline"""
    r, b = x + w - 1, y + h - 1
    d.polygon([(x, y), (x + deep, y - deep), (r + deep, y - deep), (r, y)], top, K)
    d.polygon([(r, y), (r + deep, y - deep), (r + deep, b - deep), (r, b)], side, K)
    d.rectangle([x, y, r, b], front, K)


def leds(d, x, y, colours, step=3):
    for i, c in enumerate(colours):
        d.rectangle([x + i * step, y, x + i * step + 1, y + 1], c)


def fortinet(d):
    slab(d, 1, 8, 26, 22, 4, RED, "#ff8080", MAROON)
    for row in range(4):
        y = 8 + row * 5 + (row > 0)
        d.line([2, y + 5, 25, y + 5], MAROON)
        for x in ((9, 18) if row % 2 == 0 else (5, 13, 22)):
            d.line([x, y + 1, x, y + 5], MAROON)
    d.line([2, 9, 8, 9], "#ff8080")
    for x, y in ((6, 15), (14, 15), (2, 20), (10, 20), (19, 20), (6, 25), (14, 25)):
        d.line([x, y, x + 3, y], "#ff8080")


def mikrotik(d):
    for x in (5, 24):
        d.rectangle([x, 3, x + 2, 18], D, K)
    slab(d, 1, 20, 27, 9, 3, W, W, G)
    d.rectangle([3, 22, 25, 26], D)
    for i in range(5):
        d.rectangle([4 + i * 4, 23, 6 + i * 4, 25], K)
        d.point([5 + i * 4, 23], LIME if i != 3 else YEL)
    d.rectangle([24, 23, 25, 24], CYAN)


def lancom(d):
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


def unifi(d):
    d.ellipse([2, 2, 29, 29], D, K)
    d.ellipse([3, 3, 28, 28], G)
    d.ellipse([3, 3, 26, 26], W)
    d.ellipse([9, 9, 22, 22], BLUE)
    d.ellipse([11, 11, 20, 20], W)


def cisco(d):
    for i in (2, 1, 0):
        y = 6 + i * 8
        slab(d, 1, y, 26, 8, 4, TEAL, CYAN if i == 0 else TEAL, "#004040")
        d.line([2, y + 1, 25, y + 1], "#40c0c0")
        for k in range(5):
            d.rectangle([3 + k * 3, y + 3, 4 + k * 3, y + 5], K)
        leds(d, 20, y + 3, (LIME, (YEL, LIME, LIME)[i]))


def aruba(d):
    # radio waves above a square access point
    for r in (13, 9, 5):
        d.arc([15 - r, 13 - r, 16 + r, 14 + r], 215, 325, K, 3)
        d.arc([16 - r, 14 - r, 15 + r, 13 + r], 217, 323, ORANGE)
    slab(d, 2, 17, 25, 13, 3, W, W, G)
    d.rectangle([3, 26, 25, 28], ORANGE)
    d.line([3, 25, 25, 25], G)
    leds(d, 5, 20, (LIME, LIME, YEL))


def alcatel(d):
    # desk telephone
    d.polygon([(7, 13), (24, 13), (29, 24), (29, 29), (2, 29), (2, 24)], PURPLE, K)
    d.line([8, 14, 23, 14], PLUM)
    d.line([7, 15, 3, 24], PLUM)
    d.line([3, 26, 28, 26], "#400040")
    d.polygon([(5, 4), (26, 4), (30, 8), (30, 13), (23, 13), (22, 9), (9, 9), (8, 13), (1, 13), (1, 8)], PURPLE, K)
    d.line([6, 5, 25, 5], PLUM)
    d.line([5, 6, 3, 8], PLUM)
    d.ellipse([9, 13, 22, 25], W, K)
    for x, y in ((15, 15), (18, 16), (20, 18), (18, 22), (15, 23), (12, 22), (10, 19), (11, 16)):
        d.rectangle([x, y, x + 1, y + 1], K)
    d.rectangle([15, 18, 16, 20], PURPLE)


def innovaphone(d):
    # IP phone: handset on the left, display and keys on the right
    d.polygon([(5, 6), (28, 6), (30, 29), (3, 29)], "#404040", K)
    d.line([12, 7, 27, 7], D)
    d.rectangle([12, 9, 26, 16], "#80ffc0", K)
    d.line([14, 11, 21, 11], GREEN)
    d.line([14, 13, 24, 13], GREEN)
    for r in range(3):
        for c in range(4):
            d.rectangle([13 + c * 4, 19 + r * 3, 14 + c * 4, 20 + r * 3], W if c < 3 else LIME if r == 0 else G)
    d.rectangle([2, 3, 9, 10], D, K)
    d.rectangle([2, 22, 9, 29], D, K)
    d.rectangle([3, 9, 7, 23], D, K)
    d.line([4, 5, 4, 27], G)
    d.line([4, 9, 6, 9], D)
    d.rectangle([5, 8, 6, 24], D)


def proxmox(d):
    slab(d, 1, 22, 27, 8, 3, D, G, "#404040")
    leds(d, 4, 25, (LIME, LIME, ORANGE))
    d.line([16, 25, 25, 25], K)
    d.line([16, 27, 25, 27], K)
    d.polygon([(6, 1), (12, 1), (25, 19), (19, 19)], G, K)
    d.polygon([(8, 2), (11, 2), (22, 17), (19, 17)], W)
    d.polygon([(19, 1), (25, 1), (12, 19), (6, 19)], ORANGE, K)
    d.line([20, 2, 8, 18], "#ffc080")


def vmware(d):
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


def hyperv(d):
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


def homelab(d):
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


def reversing(d):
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


def cog(d, cx, cy, r, teeth, fill, shade):
    for grow, c in ((1, K), (0, shade)):
        for i in range(teeth):
            a = 2 * math.pi * i / teeth
            x, y = math.cos(a), math.sin(a)
            t = r * .17 + grow
            d.polygon([(cx + x * (r + grow) - y * t, cy + y * (r + grow) + x * t),
                       (cx + x * (r + grow) + y * t, cy + y * (r + grow) - x * t),
                       (cx + y * t, cy - x * t), (cx - y * t, cy + x * t)], c if grow else fill)
        q = r * .7 + grow
        d.ellipse([cx - q, cy - q, cx + q, cy + q], c if grow else fill)
    q = r * .3
    d.ellipse([cx - q, cy - q, cx + q, cy + q], (0, 0, 0, 0), K)


def automation(d):
    cog(d, 11.5, 19.5, 11, 8, YEL, OLIVE)
    cog(d, 24, 7, 6.5, 6, G, D)


def fedora(d):
    d.polygon([(0, 19), (3, 18), (28, 18), (31, 19), (31, 21), (27, 24), (20, 26), (11, 26), (4, 24), (0, 21)], BLUE, K)
    d.line([4, 23, 11, 25, 20, 25, 27, 23], NAVY)
    d.polygon([(6, 20), (8, 8), (11, 5), (15, 7), (17, 7), (21, 5), (24, 8), (26, 20), (20, 22), (12, 22)], BLUE, K)
    d.line([9, 10, 11, 7], "#8080ff")
    d.line([9, 11, 9, 14], "#8080ff")
    d.line([15, 8, 14, 12], NAVY)
    d.line([22, 8, 24, 15], NAVY)
    d.line([23, 8, 24, 13], NAVY)
    d.polygon([(7, 16), (13, 18), (19, 18), (25, 16), (26, 20), (20, 22), (12, 22), (6, 20)], K)


ICONS = [
    ("fortinet", fortinet, "Fortinet"), ("mikrotik", mikrotik, "MikroTik"), ("lancom", lancom, "LANCOM"),
    ("unifi", unifi, "UniFi"), ("cisco", cisco, "Cisco"),
    ("aruba", aruba, "Aruba / HPE"), ("alcatel", alcatel, "Alcatel"), ("innovaphone", innovaphone, "innovaphone"),
    ("proxmox", proxmox, "Proxmox"),
    ("vmware", vmware, "VMware"), ("hyperv", hyperv, "Hyper-V\n(sadly)"), ("homelab", homelab, "Homelab"),
    ("reversing", reversing, "Reverse\nengineering"), ("automation", automation, "Automation"),
    ("fedora", fedora, "Fedora 45"),
]


def font(name, size):
    return ImageFont.truetype(f"/usr/share/fonts/truetype/liberation/Liberation{name}.ttf", size, layout_engine=ImageFont.Layout.BASIC)


def poster(ink):
    """the whole README picture: name on top, 5 x 3 icons, one piece"""
    col = 84
    im = Image.new("RGBA", (col * 5, 240))
    d = ImageDraw.Draw(im)
    d.fontmode = "1"
    d.text((col * 5 // 2, 18), "cl4nk-er", ink, font("Serif-Bold", 32), "mm")
    for i, (_, draw, label) in enumerate(ICONS):
        x, y = i % 5 * col, 46 + i // 5 * 64
        pic, pd = new()
        draw(pd)
        im.alpha_composite(pic, (x + (col - 32) // 2, y))
        for n, line in enumerate(label.split("\n")):
            d.text((x + col // 2, y + 42 + n * 11), line, ink, font("Sans-Regular", 11), "mm")
    return im.resize((im.width * 4, im.height * 4), Image.NEAREST)


if __name__ == "__main__":
    readme, site = sys.argv[1:]
    poster("#000000").save(f"{readme}/light.png", optimize=True)
    poster("#ffffff").save(f"{readme}/dark.png", optimize=True)
    for name, draw, _ in ICONS:
        pic, pd = new()
        draw(pd)
        pic.save(f"{site}/{name}.png", optimize=True)
