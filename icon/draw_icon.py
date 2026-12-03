"""draw_icon.py  03-Dec-2026  LisaTeachText icon art, 48 x 32, dark = ink: a sheet of paper with a folded
corner and lines of text, a scroll bar down its right side (a page you read and scroll).  Then lisaicon2.py
packs it into a Lisa icon font file on the proven structure (TattleTale's TTLICONA.BIN, itself from T419307)."""
from PIL import Image, ImageDraw
W, H = 48, 32
im = Image.new('L', (W, H), 255)
d = ImageDraw.Draw(im)
L, T, R, B, F = 10, 1, 37, 30, 6          # sheet: left, top, right, bottom, fold size
# outline with the top-right corner cut
d.line([L, T, R - F, T], fill=0)
d.line([R - F, T, R, T + F], fill=0)
d.line([R, T + F, R, B], fill=0)
d.line([L, B, R, B], fill=0)
d.line([L, T, L, B], fill=0)
# the fold
d.line([R - F, T, R - F, T + F], fill=0)
d.line([R - F, T + F, R, T + F], fill=0)
# a heading line, then text lines of different lengths (left of the scroll bar)
d.line([L + 3, 5, L + 13, 5], fill=0)
for y, x2 in ((9, 26), (12, 29), (15, 24), (18, 29), (21, 27), (24, 20)):
    d.line([L + 3, y, x2, y], fill=0)
# scroll bar strip inside the right edge: box, arrows, thumb
sx = R - 5
d.line([sx, T + F + 1, sx, B - 1], fill=0)
d.point([(sx + 2, T + F + 2), (sx + 1, T + F + 3), (sx + 2, T + F + 3), (sx + 3, T + F + 3)], fill=0)
d.point([(sx + 1, B - 3), (sx + 2, B - 3), (sx + 3, B - 3), (sx + 2, B - 2)], fill=0)
d.rectangle([sx + 1, 14, sx + 3, 18], fill=0)
im.save('ltx_icon_A.png')
im.resize((W * 8, H * 8), Image.NEAREST).save('ltx_icon_A_x8.png')
print('ok')
