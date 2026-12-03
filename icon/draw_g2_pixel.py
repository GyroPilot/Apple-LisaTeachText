"""draw_g2_pixel.py  3-Dec-2026 (Tim chose G2: "can you make the M look better?"): README drawn as a hand-made pixel
font (2-pixel stems, 8 rows) instead of a shrunk Arial, over the small Lisa of G2.  Two M shapes: a short V (M1) and a
deep V (M2).  Writes g2_m1.png, g2_m2.png and g2_pixel_sheet.png."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
H = os.path.dirname(os.path.abspath(__file__))
W, Hh = 48, 32
G = {
 'R': ["XXXXXX.", "XX...XX", "XX...XX", "XXXXXX.", "XX.XX..", "XX..XX.", "XX...XX", "XX...XX"],
 'E': ["XXXXXXX", "XX.....", "XX.....", "XXXXXX.", "XX.....", "XX.....", "XX.....", "XXXXXXX"],
 'A': ["..XXX..", ".XX.XX.", "XX...XX", "XX...XX", "XXXXXXX", "XX...XX", "XX...XX", "XX...XX"],
 'D': ["XXXXX..", "XX..XX.", "XX...XX", "XX...XX", "XX...XX", "XX...XX", "XX..XX.", "XXXXX.."],
}
M1 = ["XX....XX", "XXX..XXX", "XXXXXXXX", "XX.XX.XX", "XX....XX", "XX....XX", "XX....XX", "XX....XX"]
M2 = ["XX....XX", "XXX..XXX", "XX.XX.XX", "XX.XX.XX", "XX.XX.XX", "XX....XX", "XX....XX", "XX....XX"]

def word(d, glyphs, y0=0):
    x = 0
    for g in glyphs:
        for r, row in enumerate(g):
            for c, ch in enumerate(row):
                if ch == 'X': d.point((x + c, y0 + r), fill=0)
        x += len(g[0]) + 1

def lisa(d, top, h):
    bot = top + h - 4
    d.rectangle([4, top, 43, bot], outline=0)
    d.rectangle([7, top + 2, 30, bot - 2], outline=0)
    for k, y in enumerate(range(top + 4, bot - 3, 2)):
        d.line([9, y, 25 - (4 if k % 2 else 0), y], fill=0)
    d.line([27, top + 3, 27, bot - 3], fill=0)
    d.rectangle([27, top + 5 + (h - 14) // 3, 28, top + 7 + (h - 14) // 3], fill=0)
    d.rectangle([33, top + 6, 40, top + 7], outline=0)
    d.rectangle([3, bot + 2, 44, bot + 3], outline=0)

V = {}
for k, M in (('g2_m1', M1), ('g2_m2', M2)):
    im = Image.new('L', (W, Hh), 255); d = ImageDraw.Draw(im)
    word(d, [G['R'], G['E'], G['A'], G['D'], M, G['E']])
    lisa(d, 10, 22)
    im.save(os.path.join(H, k + '.png')); V[k] = im
S = 6; cw, ch = W * S + 70, Hh * S + 110
sheet = Image.new('L', (cw * 3, ch), 255); sd = ImageDraw.Draw(sheet)
lf = ImageFont.truetype(r'C:\Windows\Fonts\segoeuib.ttf', 22); sf = ImageFont.truetype(r'C:\Windows\Fonts\segoeui.ttf', 18)
old = Image.open(os.path.join(H, 'G2.png'))
for i, (name, im) in enumerate([('G2 before (shrunk font)', old), ('G2-M1: short V', V['g2_m1']), ('G2-M2: deep V', V['g2_m2'])]):
    x, y = i * cw + 20, 10
    sd.rectangle([x - 2, y - 2, x + W * S + 1, y + Hh * S + 1], outline=200)
    sheet.paste(im.resize((W * S, Hh * S), Image.NEAREST), (x, y))
    sheet.paste(im.resize((W * 2, int(Hh * 2 / 1.4))), (x, y + Hh * S + 8))
    sd.text((x + W * 2 + 12, y + Hh * S + 14), 'about the size on the Lisa', font=sf, fill=110)
    sd.text((x, y + Hh * S + 64), name, font=lf, fill=0)
sheet.save(os.path.join(H, 'g2_pixel_sheet.png')); print('ok')
