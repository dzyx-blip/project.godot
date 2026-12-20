#!/usr/bin/env python3
"""Membuat ilustrasi PLACEHOLDER bergaya kartun lembut untuk LIA.

Ini bukan aset final. Tujuannya supaya proyek langsung bisa dijalankan dan seluruh
nama file/ukuran sudah benar. Timpa file di assets/art/ dengan gambar tangan asli
dengan nama dan ukuran kanvas yang sama (lihat docs/ASSET_GUIDE.md).

Pakai:  python3 tools/make_placeholder_art.py
Butuh:  pip install pillow
"""
import math
import os
from PIL import Image, ImageDraw, ImageFilter

S = 4  # supersampling agar tepi halus
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "art")
OL = (122, 85, 96, 255)
SKIN = (255, 238, 228, 255)


def canvas(w, h):
    return Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))


def fin(im, w, h):
    return im.resize((w, h), Image.LANCZOS)


def _o(ow):
    return (OL, int(ow * S)) if ow else (None, 0)


def ell(d, cx, cy, rx, ry, fill, ow=2.2):
    oc, w = _o(ow)
    d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], fill=fill, outline=oc, width=w)


def poly(d, pts, fill, ow=2.2):
    P = [(x * S, y * S) for x, y in pts]
    d.polygon(P, fill=fill)
    if ow:
        d.line(P + [P[0]], fill=OL, width=int(ow * S), joint="curve")


def rrect(d, x0, y0, x1, y1, r, fill, ow=2.2):
    oc, w = _o(ow)
    d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], r * S, fill=fill, outline=oc, width=w)


def line(d, pts, w=2.2, col=OL):
    d.line([(x * S, y * S) for x, y in pts], fill=col, width=int(w * S), joint="curve")


def arc(d, cx, cy, rx, ry, a0, a1, w=2.2, col=OL):
    d.arc([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], a0, a1, fill=col, width=int(w * S))


def heart_pts(cx, cy, s):
    pts = []
    for i in range(48):
        t = math.tau * i / 48
        x = 16 * math.sin(t) ** 3
        y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        pts.append((cx + x * s / 16, cy + y * s / 16))
    return pts


def star_pts(cx, cy, ro, ri):
    pts = []
    for i in range(10):
        r = ro if i % 2 == 0 else ri
        a = -math.pi / 2 + i * math.pi / 5
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def glow(im, cx, cy, r, col):
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=col[3])
    mask = mask.filter(ImageFilter.GaussianBlur(r * S * 0.45))
    layer = Image.new("RGBA", im.size, col[:3] + (0,))
    layer.putalpha(mask)
    return Image.alpha_composite(layer, im)


def save(im, w, h, sub, name):
    d = os.path.join(OUT, sub)
    os.makedirs(d, exist_ok=True)
    fin(im, w, h).save(os.path.join(d, name + ".png"))


# --------------------------------------------------------------------------- karakter
def chibi(expr="neutral", hair=(200, 134, 140, 255), dress=(240, 150, 165, 255), beret=(224, 122, 134, 255),
          bag=True, braid=True):
    im = canvas(192, 256)
    d = ImageDraw.Draw(im)
    hl = tuple(min(255, c + 25) for c in hair[:3]) + (255,)
    # rambut belakang
    ell(d, 96, 96, 72, 76, hair)
    ell(d, 40, 150, 20, 48, hair)
    ell(d, 152, 150, 20, 48, hair)
    if braid:
        for cy, r in [(168, 14), (188, 14), (207, 13)]:
            ell(d, 44, cy, r, r + 2, hair)
        ell(d, 44, 224, 9, 9, (120, 190, 130, 255))
    # kaki dan sepatu
    rrect(d, 78, 218, 92, 246, 5, (96, 70, 80, 255))
    rrect(d, 100, 218, 114, 246, 5, (96, 70, 80, 255))
    ell(d, 84, 248, 15, 7, (214, 90, 104, 255))
    ell(d, 108, 248, 15, 7, (214, 90, 104, 255))
    # gaun
    poly(d, [(68, 150), (124, 150), (146, 228), (46, 228)], dress)
    for i in range(7):
        ell(d, 52 + i * 15, 228, 9, 7, (255, 250, 250, 255), 1.6)
    rrect(d, 70, 170, 122, 179, 3, (150, 92, 84, 255), 2)
    ell(d, 96, 153, 20, 10, (255, 250, 250, 255), 2)
    for y in (166, 176):
        ell(d, 96, y, 2.6, 2.6, (214, 120, 130, 255), 0)
    # lengan
    ell(d, 62, 176, 11, 20, dress)
    ell(d, 130, 176, 11, 20, dress)
    ell(d, 61, 196, 8, 8, SKIN, 2)
    ell(d, 131, 196, 8, 8, SKIN, 2)
    if bag:
        line(d, [(74, 152), (128, 198)], 2.4, (150, 92, 84, 255))
        poly(d, heart_pts(130, 206, 17), (255, 150, 182, 255), 2)
    # kepala
    ell(d, 96, 100, 64, 58, SKIN)
    # poni
    bang = [(33, 94), (36, 56), (60, 36), (96, 28), (132, 36), (156, 56), (159, 94), (146, 82), (130, 76), (112, 70), (96, 66), (80, 70), (62, 76), (46, 82)]
    poly(d, bang, hair, 0)
    line(d, [(33, 94), (36, 56), (60, 36), (96, 28), (132, 36), (156, 56), (159, 94)], 2.2)
    line(d, [(64, 44), (96, 36), (128, 44)], 3, hl)
    for x0 in (70, 96, 122):
        line(d, [(x0, 40), (x0 - 6, 66)], 1.6, hl)
    # beret
    if beret:
        ell(d, 98, 40, 60, 24, beret)
        ell(d, 120, 20, 5, 5, beret)
        for dx, dy in [(-3, -5), (4, -2), (-4, 4)]:
            ell(d, 76 + dx, 40 + dy, 6, 6, (120, 190, 130, 255), 1.4)
    # blush
    ell(d, 58, 120, 11, 6, (255, 190, 196, 255), 0)
    ell(d, 134, 120, 11, 6, (255, 190, 196, 255), 0)
    # mata & mulut
    dark = (90, 58, 69, 255)
    ex = [74, 118]
    if expr == "happy":
        for cx in ex:
            arc(d, cx, 106, 11, 10, 200, 340, 3.4, dark)
        ell(d, 96, 126, 13, 10, (214, 90, 104, 255), 2)
        ell(d, 96, 131, 7, 4, (255, 150, 160, 255), 0)
    else:
        ry = 16 if expr == "surprised" else 14
        rx = 12 if expr == "surprised" else 11
        for cx in ex:
            ell(d, cx, 102, rx, ry, dark, 0)
            ell(d, cx + 4, 96, 4.5, 4.5, (255, 255, 255, 255), 0)
            ell(d, cx - 3, 108, 2.2, 2.2, (255, 255, 255, 255), 0)
        if expr == "surprised":
            ell(d, 96, 126, 6, 8, (214, 90, 104, 255), 2)
        elif expr == "curious":
            line(d, [(106, 80), (130, 74)], 3, dark)
            arc(d, 98, 121, 7, 5, 20, 160, 2.6, OL)
        else:
            arc(d, 96, 118, 9, 6, 20, 160, 2.6, OL)
    return fin(im, 192, 256)


def you():
    im = canvas(192, 256)
    d = ImageDraw.Draw(im)
    hair = (186, 148, 132, 255)
    sweater = (248, 217, 168, 255)
    jeans = (186, 211, 214, 255)
    # celana & sepatu
    rrect(d, 70, 212, 94, 242, 5, jeans)
    rrect(d, 98, 212, 122, 242, 5, jeans)
    line(d, [(70, 232), (94, 232)], 2, (140, 170, 176, 255))
    line(d, [(98, 232), (122, 232)], 2, (140, 170, 176, 255))
    ell(d, 82, 248, 17, 8, (236, 138, 98, 255))
    ell(d, 110, 248, 17, 8, (236, 138, 98, 255))
    # sweter oversize
    poly(d, [(56, 150), (136, 150), (152, 218), (40, 218)], sweater)
    ell(d, 44, 192, 15, 27, sweater)
    ell(d, 148, 192, 15, 27, sweater)
    ell(d, 40, 218, 8, 8, SKIN, 2)
    ell(d, 152, 218, 8, 8, SKIN, 2)
    ell(d, 96, 152, 18, 9, (255, 250, 250, 255), 2)
    for cx, cy in [(78, 186), (118, 196), (96, 170)]:
        ell(d, cx, cy, 8, 6, (240, 190, 140, 255), 0)
    # kepala
    ell(d, 96, 98, 60, 56, hair)
    ell(d, 96, 104, 56, 52, SKIN)
    # rambut
    poly(d, [(38, 100), (42, 56), (96, 36), (150, 56), (154, 100), (140, 78), (120, 92), (100, 74), (76, 92), (56, 78)], hair)
    poly(d, [(92, 38), (100, 14), (112, 32)], hair, 2)  # ahoge
    # telur goreng di rambut
    ell(d, 62, 52, 20, 13, (255, 252, 246, 255))
    ell(d, 62, 52, 8, 6, (255, 214, 110, 255), 1.4)
    # tunas
    line(d, [(140, 50), (148, 32)], 2.4, (110, 150, 90, 255))
    ell(d, 150, 28, 8, 5, (140, 175, 100, 255), 1.6)
    # pipi & plester
    ell(d, 62, 120, 10, 6, (255, 190, 190, 255), 0)
    rrect(d, 124, 110, 140, 122, 3, (255, 245, 232, 255), 1.6)
    # mata & mulut
    dark = (90, 62, 56, 255)
    for cx in (76, 116):
        ell(d, cx, 106, 8, 12, dark, 0)
        ell(d, cx, 108, 4.5, 7, (120, 160, 150, 255), 0)
        ell(d, cx + 3, 101, 3.4, 3.4, (255, 255, 255, 255), 0)
    arc(d, 96, 122, 8, 5, 20, 160, 2.6, OL)
    return fin(im, 192, 256)


def animal(kind):
    im = canvas(192, 192)
    d = ImageDraw.Draw(im)
    if kind == "mochi":
        fur, inner = (255, 252, 250, 255), (255, 190, 205, 255)
        ell(d, 70, 38, 14, 40, fur)
        ell(d, 70, 42, 7, 28, inner, 0)
        ell(d, 122, 38, 14, 40, fur)
        ell(d, 122, 42, 7, 28, inner, 0)
    elif kind == "miu":
        fur, inner = (252, 236, 208, 255), (255, 190, 205, 255)
        poly(d, [(54, 78), (60, 30), (96, 66)], fur)
        poly(d, [(138, 78), (132, 30), (96, 66)], fur)
        poly(d, [(62, 68), (64, 44), (82, 64)], inner, 0)
        poly(d, [(130, 68), (128, 44), (110, 64)], inner, 0)
        line(d, [(150, 150), (176, 130), (172, 100)], 9, OL)
        line(d, [(150, 150), (176, 130), (172, 100)], 5, fur)
    else:
        fur, inner = (200, 154, 122, 255), (240, 205, 180, 255)
        ell(d, 62, 60, 17, 17, fur)
        ell(d, 62, 60, 8, 8, inner, 0)
        ell(d, 130, 60, 17, 17, fur)
        ell(d, 130, 60, 8, 8, inner, 0)
    ell(d, 96, 142, 52, 40, fur)
    ell(d, 96, 98, 54, 46, fur)
    ell(d, 66, 178, 16, 9, fur)
    ell(d, 126, 178, 16, 9, fur)
    if kind == "bubu":
        ell(d, 96, 114, 22, 16, inner)
        ell(d, 96, 108, 7, 5, (110, 70, 70, 255), 0)
    else:
        ell(d, 96, 112, 6, 4, (255, 150, 170, 255), 1.4)
    for cx in (76, 116):
        ell(d, cx, 96, 6, 8, (90, 58, 69, 255), 0)
        ell(d, cx + 2, 93, 2.2, 2.2, (255, 255, 255, 255), 0)
    ell(d, 58, 112, 9, 5, (255, 190, 196, 255), 0)
    ell(d, 134, 112, 9, 5, (255, 190, 196, 255), 0)
    if kind == "miu":
        for sx in (-1, 1):
            line(d, [(96 + sx * 22, 112), (96 + sx * 50, 106)], 1.6)
            line(d, [(96 + sx * 22, 116), (96 + sx * 50, 120)], 1.6)
    if kind == "mochi":
        poly(d, [(96, 132), (72, 120), (72, 144)], (255, 150, 180, 255), 1.8)
        poly(d, [(96, 132), (120, 120), (120, 144)], (255, 150, 180, 255), 1.8)
    return fin(im, 192, 192)


def fairy():
    im = canvas(128, 128)
    im = glow(im, 64, 70, 54, (255, 240, 180, 160))
    d = ImageDraw.Draw(im)
    ell(d, 32, 56, 24, 34, (200, 232, 247, 255))
    ell(d, 96, 56, 24, 34, (200, 232, 247, 255))
    ell(d, 64, 84, 15, 22, (220, 203, 250, 255))
    ell(d, 64, 50, 20, 19, SKIN)
    ell(d, 64, 36, 22, 12, (255, 214, 231, 255))
    for cx in (57, 71):
        ell(d, cx, 52, 3, 4, (90, 58, 69, 255), 0)
    arc(d, 64, 60, 5, 3, 20, 160, 1.8)
    return fin(im, 128, 128)


def bird():
    im = canvas(128, 128)
    d = ImageDraw.Draw(im)
    ell(d, 62, 76, 40, 32, (150, 205, 240, 255))
    ell(d, 56, 82, 22, 16, (200, 232, 247, 255), 1.8)
    ell(d, 86, 56, 22, 20, (150, 205, 240, 255))
    poly(d, [(104, 56), (122, 62), (104, 68)], (255, 190, 120, 255), 1.8)
    ell(d, 90, 52, 4, 5, (90, 58, 69, 255), 0)
    poly(d, [(22, 70), (4, 52), (28, 58)], (150, 205, 240, 255), 1.8)
    line(d, [(52, 106), (52, 118)], 3)
    line(d, [(72, 106), (72, 118)], 3)
    return fin(im, 128, 128)


def sign():
    im = canvas(128, 160)
    d = ImageDraw.Draw(im)
    rrect(d, 56, 70, 72, 150, 4, (170, 124, 96, 255))
    rrect(d, 14, 14, 114, 86, 12, (255, 238, 206, 255))
    poly(d, heart_pts(64, 52, 32), (255, 150, 182, 255), 2)
    for cx in (30, 98):
        ell(d, cx, 150, 8, 6, (255, 183, 208, 255), 1.6)
    return fin(im, 128, 160)


# --------------------------------------------------------------------------- objek
def flower_img(petal=(255, 170, 200, 255), center=(255, 236, 150, 255), stem=False, size=96):
    im = canvas(size, size)
    d = ImageDraw.Draw(im)
    cx, cy = size / 2, size / 2 - (6 if stem else 0)
    if stem:
        line(d, [(cx, cy + 10), (cx, size - 6)], 5, (110, 170, 120, 255))
        ell(d, cx + 12, size - 22, 10, 5, (140, 200, 140, 255), 1.6)
    for i in range(5):
        a = math.tau * i / 5 - math.pi / 2
        ell(d, cx + math.cos(a) * 17, cy + math.sin(a) * 17, 13, 13, petal, 2)
    ell(d, cx, cy, 10, 10, center, 2)
    return fin(im, size, size)


def make_objects():
    o = "objects"
    save(flower_img(), 96, 96, o, "flower")
    for name, col in {"pink": (255, 170, 200, 255), "lavender": (200, 175, 245, 255), "yellow": (255, 224, 120, 255),
                      "mint": (170, 225, 190, 255), "sky": (160, 210, 245, 255)}.items():
        save(flower_img(col, (255, 255, 255, 255), True), 96, 96, o, "switch_" + name)
    im = canvas(96, 96)
    d = ImageDraw.Draw(im)
    poly(d, star_pts(48, 50, 38, 17), (255, 226, 120, 255), 2.4)
    ell(d, 40, 40, 4, 4, (255, 255, 255, 255), 0)
    save(im, 96, 96, o, "star")
    im = canvas(96, 96)
    d = ImageDraw.Draw(im)
    rrect(d, 12, 26, 84, 72, 6, (255, 238, 242, 255))
    poly(d, [(12, 28), (48, 54), (84, 28)], (255, 214, 226, 255), 2.2)
    poly(d, heart_pts(48, 54, 16), (224, 86, 140, 255), 1.8)
    save(im, 96, 96, o, "letter")
    im = canvas(96, 96)
    d = ImageDraw.Draw(im)
    im = glow(im, 48, 48, 40, (220, 203, 250, 170))
    d = ImageDraw.Draw(im)
    poly(d, [(48, 8), (74, 36), (62, 84), (34, 84), (22, 36)], (206, 186, 250, 255), 2.4)
    line(d, [(48, 14), (40, 40), (46, 78)], 2, (255, 255, 255, 255))
    save(im, 96, 96, o, "memory")
    im = canvas(96, 96)
    im = glow(im, 48, 50, 40, (255, 226, 130, 170))
    d = ImageDraw.Draw(im)
    poly(d, heart_pts(48, 50, 40), (255, 206, 90, 255), 2.4)
    line(d, [(32, 38), (38, 31)], 4, (255, 255, 255, 255))
    save(im, 96, 96, o, "heart")
    im = canvas(96, 128)
    d = ImageDraw.Draw(im)
    rrect(d, 44, 44, 52, 124, 3, (170, 124, 96, 255), 2.2)
    line(d, [(48, 40), (72, 40), (72, 48)], 3)
    rrect(d, 54, 46, 90, 90, 8, (255, 240, 200, 255))
    poly(d, heart_pts(72, 70, 20), (255, 150, 182, 255), 1.8)
    ell(d, 72, 44, 12, 5, (200, 160, 200, 255), 1.8)
    ell(d, 48, 124, 14, 5, (170, 140, 150, 255), 1.6)
    save(im, 96, 128, o, "checkpoint")
    # lengkung mawar (pintu keluar)
    im = canvas(192, 256)
    d = ImageDraw.Draw(im)
    ell(d, 96, 112, 82, 72, (246, 212, 226, 255), 3)
    d.rectangle([14 * S, 112 * S, 178 * S, 252 * S], fill=(246, 212, 226, 255))
    line(d, [(14, 112), (14, 250)], 3)
    line(d, [(178, 112), (178, 250)], 3)
    ell(d, 96, 112, 52, 46, (255, 244, 250, 255), 2.4)
    d.rectangle([44 * S, 112 * S, 148 * S, 252 * S], fill=(255, 244, 250, 255))
    line(d, [(44, 112), (44, 250)], 2.4)
    line(d, [(148, 112), (148, 250)], 2.4)
    for i in range(13):
        a = math.pi + math.pi * i / 12
        x, y = 96 + math.cos(a) * 66, 112 + math.sin(a) * 58
        ell(d, x, y, 11, 11, (224, 86, 140, 255) if i % 2 == 0 else (255, 160, 190, 255), 1.8)
        ell(d, x + 9, y + 6, 6, 4, (110, 170, 120, 255), 1.2)
    for x in (29, 163):
        for y in (150, 190, 226):
            ell(d, x, y, 9, 9, (224, 86, 140, 255), 1.8)
    save(im, 192, 256, o, "exit_arch")


def make_ui():
    im = canvas(256, 256)
    d = ImageDraw.Draw(im)
    rrect(d, 8, 8, 248, 248, 56, (255, 214, 231, 255), 5)
    poly(d, heart_pts(128, 130, 120), (240, 110, 160, 255), 5)
    poly(d, star_pts(190, 58, 26, 12), (255, 236, 150, 255), 3)
    line(d, [(88, 104), (98, 92)], 8, (255, 255, 255, 255))
    save(im, 256, 256, "ui", "icon")


def main():
    for expr in ("neutral", "happy", "surprised", "curious"):
        save(chibi(expr), 192, 256, "characters", "lia_" + expr) if False else fin_save(chibi(expr), "characters", "lia_" + expr)
    fin_save(you(), "characters", "you")
    fin_save(chibi("neutral", (110, 96, 160, 255), (150, 205, 200, 255), None, False, False), "characters", "villager")
    for k in ("mochi", "miu", "bubu"):
        fin_save(animal(k), "characters", k)
    fin_save(fairy(), "characters", "fairy")
    fin_save(bird(), "characters", "bird")
    fin_save(sign(), "characters", "sign")
    make_objects()
    make_ui()
    print("Placeholder art ditulis ke", os.path.normpath(OUT))


def fin_save(img, sub, name):
    d = os.path.join(OUT, sub)
    os.makedirs(d, exist_ok=True)
    img.save(os.path.join(d, name + ".png"))


if __name__ == "__main__":
    main()
