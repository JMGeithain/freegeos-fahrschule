#!/usr/bin/env python3
"""Programmsymbol von Fahrschule: rotes Fahrschulauto von vorn mit
Dachschild "L" auf durchsichtigem Grund, in den 16 GEOS-Farben.
Erzeugt Fahrschule/ficon.goh (gross 64x40, normal 48x30, klein 32x20,
Werkzeug 15x15), icon/fahrschule-64x40.pcx zum Nachbearbeiten im
Icon-Editor und icon/vorschau.png.   Aufruf: python3 tools/make_icon.py"""
import os
from PIL import Image, ImageDraw

here = os.path.dirname(os.path.abspath(__file__))
GEOS = [(0,0,0),(0,0,170),(0,170,0),(0,170,170),(170,0,0),(170,0,170),(170,85,0),
        (170,170,170),(85,85,85),(85,85,255),(85,255,85),(85,255,255),(255,85,85),
        (255,85,255),(255,255,85),(255,255,255)]
T = 16                                      # durchsichtig
BLACK, BLUE, CYAN, RED, LGRAY, DGRAY, LCYAN, LRED, YELLOW, WHITE = 0, 1, 3, 4, 7, 8, 11, 12, 14, 15


def car(W, H):
    """Auto von vorn; Entwurf in 64x40, auf W x H umgerechnet"""
    im = Image.new('P', (W, H), T)
    d = ImageDraw.Draw(im)
    s = min(W / 64, H / 40)
    ox, oy = (W - 64 * s) / 2, (H - 40 * s) / 2
    X = lambda v: int(round(ox + v * s))
    Y = lambda v: int(round(oy + v * s))
    R = lambda a, b, c, e, f, o=None: d.rectangle((X(a), Y(b), max(X(a), X(c) - 1), max(Y(b), Y(e) - 1)), fill=f, outline=o)
    P = lambda pts, f, o=None: d.polygon([(X(x), Y(y)) for x, y in pts], fill=f, outline=o)
    R(12, 31, 20, 40, BLACK); R(44, 31, 52, 40, BLACK)                       # Reifen
    P([(20, 11), (43, 11), (50, 22), (13, 22)], RED, BLACK)                  # Dach
    P([(22, 13), (41, 13), (46, 21), (17, 21)], LCYAN, BLACK)                # Scheibe
    P([(11, 21), (52, 21), (55, 25), (55, 34), (8, 34), (8, 25)], RED, BLACK)  # Front
    R(11, 24, 19, 29, YELLOW, BLACK); R(45, 24, 53, 29, YELLOW, BLACK)       # Lichter
    R(23, 25, 41, 28, DGRAY)                                                 # Kuehler
    R(24, 29, 40, 33, WHITE, BLACK)                                          # Kennzeichen
    R(21, 0, 43, 11, WHITE, BLACK)                                           # Dachschild
    R(29, 2, 32, 9, BLUE); R(29, 7, 37, 9, BLUE)                             # L
    return im


def small():
    """15x15 fuer Werkzeugleisten: nur Schild mit L"""
    im = Image.new('P', (15, 15), T)
    d = ImageDraw.Draw(im)
    d.rectangle((1, 1, 13, 13), fill=WHITE, outline=BLACK)
    d.rectangle((5, 3, 6, 11), fill=BLUE); d.rectangle((5, 10, 10, 11), fill=BLUE)
    return im


def data(im):
    """je Zeile: Maske (1 Bit), dann Farben (4 Bit)"""
    W, H = im.size
    out = []
    for y in range(H):
        row = [im.getpixel((x, y)) for x in range(W)]
        for x in range(0, W, 8):
            out.append(sum(0x80 >> k for k in range(8) if x + k < W and row[x + k] != T))
        row = [0 if v == T else v for v in row] + [0]
        out += [(row[x] << 4) | row[x + 1] for x in range(0, W, 2)]
    return out


SIZES = [('FLargeIconMoniker', 'large', 'icon', car(64, 40)),
         ('FSmallIconMoniker', 'standard', 'icon', car(48, 30)),
         ('FTinyIconMoniker', 'tiny', 'icon', car(32, 20)),
         ('FMiniIconMoniker', 'tiny', 'tool', small())]
txt = '/* Erzeugt von tools/make_icon.py - Fahrschulauto mit Dachschild */\n\n'
for name, size, style, im in SIZES:
    dat, (W, H) = data(im), im.size
    txt += ('@visMoniker %s = {\n    size = %s;\n    style = %s;\n    aspectRatio = normal;\n'
            '    color = color4;\n    cachedSize = %d, %d;\n    gstring {\n'
            '\tGSDrawBitmapAtCP(%d),\n\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n'
            % (name, size, style, W, H, len(dat) + 6, W, H))
    txt += ',\n'.join('\t' + ', '.join('0x%02x' % v for v in dat[i:i + 16]) for i in range(0, len(dat), 16))
    txt += ',\n\tGSEndString()\n    }\n}\n\n'
open(os.path.join(here, '..', 'Fahrschule', 'ficon.goh'), 'w').write(txt)


def rgb(im, bg, z):
    o = Image.new('RGB', im.size, bg)
    for y in range(im.height):
        for x in range(im.width):
            if im.getpixel((x, y)) != T:
                o.putpixel((x, y), GEOS[im.getpixel((x, y))])
    return o.resize((im.width * z, im.height * z), Image.NEAREST)


big = SIZES[0][3]
pcx = Image.new('P', big.size)
pcx.putpalette(sum(map(list, GEOS), []) + [0] * 720)
pcx.putdata([15 if v == T else v for v in big.getdata()])
pcx.save(os.path.join(here, '..', 'icon', 'fahrschule-64x40.pcx'))
prev = Image.new('RGB', (680, 180), (170, 170, 170))
x = 10
for _, _, _, im in SIZES:
    prev.paste(rgb(im, (170, 170, 170), 4), (x, 10)); x += im.width * 4 + 15
prev.save(os.path.join(here, '..', 'icon', 'vorschau.png'))
