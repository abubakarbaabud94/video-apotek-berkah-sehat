#!/usr/bin/env python3
"""Pustaka bersama EP08 ke atas: perakit frame, render GPU (Intel QSV), thumbnail, sprite tambahan."""
import math, os, random, subprocess, sys
from PIL import Image, ImageDraw, ImageEnhance
from render9 import *            # membawa semua helper EP01-07
import render2 as R2

O = 0.3
ORG = hx('e8892b'); GRN = hx('7bd389')
_SC = [None]

def txt(big, vt, at, s, y, size, col=None):
    """big_text satu baris, ukuran otomatis dikecilkan agar muat lebar layar."""
    if vt >= at: big_text(big, vt, at, [(s, col)], y=y, size=min(size, int(990 / max(1, len(s)))))

def stamp(big, cx, cy, text, size, col, angle, shake=0):
    """Stempel berlatar krem supaya tetap terbaca di latar gelap atau cokelat."""
    f = font(F_TITLE, size); tmp = Image.new('RGBA', (1500, 420), (0, 0, 0, 0)); td = ImageDraw.Draw(tmp)
    w = int(td.textlength(text, font=f)) + 70; h = int(size) + 60
    td.rectangle([750 - w // 2 - 8, 210 - h // 2 - 8, 750 + w // 2 + 8, 210 + h // 2 + 8], fill=INK + (255,))
    td.rectangle([750 - w // 2, 210 - h // 2, 750 + w // 2, 210 + h // 2], fill=CREAM + (255,), outline=col + (255,), width=14)
    td.text((750, 210), text, font=f, fill=col + (255,), anchor='mm')
    tmp = tmp.rotate(angle, resample=Image.NEAREST)
    ox = random.Random(int(cx + cy + shake * 7)).randint(-shake, shake) if shake else 0
    big.paste(tmp, (int(cx - 750 + ox), int(cy - 210)), tmp)

def cta(lt, vt, at, l1="KONSULTASI DULU,", l2="BARU MINUM."):
    img = R2.sc_cta(lt).convert('RGBA')
    if vt > at: ImageDraw.Draw(img).rectangle([0, 262, 1080, 452], fill=(16, 20, 32, 235))
    big_text(img, vt, at, [(l1, None), (l2, YELLOW)], y=330, size=min(56, int(990 / max(len(l1), len(l2)))))
    return img

def ok(big, c, y, title, sub):
    """Baris centang hijau dengan judul yang otomatis dikecilkan."""
    mark_row(big, c, y, title, sub, GREEN, 'v')

def no(big, c, y, title, sub): mark_row(big, c, y, title, sub, RED, 'x')
def ask(big, c, y, title, sub): mark_row(big, c, y, title, sub, ORG, '?')

def apotek_scene(t, vt, talk_from):
    im, d = apotek_int(t)
    person(im, APT, 58, 88, t, talk=vt > talk_from, seed=4); counter(d); person(im, RAKA, 8, 112, t, talk=vt < talk_from, seed=5)
    im = light(im, (1, 1, 1), [(20, 6, 30, .2, (1, 1, .9)), (66, 6, 30, .2, (1, 1, .9))])
    big, _ = camera(im, 1.1, 40, 70)
    return big.convert('RGBA')

def view(im, zoom=1.0, fx=45, fy=80, shake=0, t=0):
    big, _ = camera(im, zoom, fx, fy, shake=shake, t=t)
    return big.convert('RGBA')

# ---------------- sprite / gambar tambahan (koordinat dunia 90x160) ----------------
def mosquito(d, cx, cy, t, k=1.0):
    f = 1 if int(t * 14) % 2 else -1
    d.polygon([(cx - 2*k, cy - 2*k), (cx - 12*k, cy - (12 + f*2)*k), (cx - 3*k, cy - 11*k)], fill=hx('cfe6f7'), outline=INK)
    d.polygon([(cx + 2*k, cy - 2*k), (cx + 12*k, cy - (12 - f*2)*k), (cx + 3*k, cy - 11*k)], fill=hx('cfe6f7'), outline=INK)
    for lx, ly in ((-12, 8), (-8, 12), (8, 12), (12, 8)): d.line([(cx, cy + k), (cx + lx*k, cy + ly*k)], fill=hx('1b1b2a'))
    d.ellipse([cx - 8*k, cy - 3*k, cx + 6*k, cy + 4*k], fill=hx('3a3a4a'), outline=INK)
    for i in (-4, 0, 3): d.line([(cx + i*k, cy - 2*k), (cx + i*k, cy + 3*k)], fill=hx('f4f4f4'))
    d.ellipse([cx + 5*k, cy - 3*k, cx + 11*k, cy + 3*k], fill=hx('3a3a4a'), outline=INK)
    d.point((cx + 9*k, cy - k), fill=RED)
    d.line([(cx + 11*k, cy + k), (cx + 20*k, cy + 8*k)], fill=INK)

def thermometer(d, x, y, level, h=44):
    R(d, x, y, 7, h, hx('f4f4f4')); d.rectangle([x - 1, y - 1, x + 7, y + h], outline=INK)
    hh = max(1, int((h - 4) * level)); R(d, x + 2, y + h - hh - 1, 3, hh, RED)
    d.ellipse([x - 3, y + h - 4, x + 9, y + h + 8], fill=RED, outline=INK)
    for i in range(4, h - 6, 6): R(d, x + 5, y + i, 2, 1, hx('6b737c'))

def raindrops(d, t, x0, y0, x1, y1, n=60, col=(160, 190, 245)):
    rnd = random.Random(int(t * 18))
    for _ in range(n):
        x, y = rnd.randrange(x0, x1), rnd.randrange(y0, y1 - 2); R(d, x, y, 1, 3, col)

def spoon_big(d, x, y, k, liquid=True):
    d.ellipse([x, y, x + 12*k, y + 8*k], fill=hx('d6dde3'), outline=INK)
    if liquid: d.ellipse([x + 2*k, y + 2*k, x + 10*k, y + 6*k], fill=hx('e8892b'))
    R(d, x + 12*k, y + 3*k, 14*k, max(2, int(2*k)), hx('d6dde3')); d.rectangle([x + 12*k, y + 3*k - 1, x + 26*k, y + 3*k + max(2, int(2*k))], outline=INK)

def syringe_up(d, x, y, fill=.5, h=40):
    R(d, x + 3, y - 10, 4, 10, hx('9aa3ad')); R(d, x, y - 12, 10, 3, hx('9aa3ad'))
    R(d, x, y, 10, h, hx('eef7fa')); d.rectangle([x - 1, y - 1, x + 10, y + h], outline=INK)
    hh = int(h * fill); R(d, x + 1, y + h - hh, 8, hh, hx('e8892b'))
    for i in range(4, h, 5): R(d, x + 6, y + i, 4, 1, INK)
    R(d, x + 4, y + h + 1, 2, 5, hx('9aa3ad'))

def cup_measure(d, x, y, w=26, h=34, fill=.5):
    d.polygon([(x, y), (x + w, y), (x + w - 3, y + h), (x + 3, y + h)], fill=hx('eef7fa'), outline=INK)
    hh = int((h - 4) * fill)
    R(d, x + 4, y + h - hh - 1, w - 7, hh, hx('e8892b'))
    for i in range(6, h, 6): R(d, x + w - 10, y + i, 6, 1, INK)

def paper_sheet(d, x, y, w, h, lines=7):
    R(d, x, y, w, h, hx('f6f1e3')); d.rectangle([x - 1, y - 1, x + w, y + h], outline=INK); R(d, x, y, w, 6, GREEN)
    for i in range(lines): R(d, x + 4, y + 11 + i * 5, w - 8 - (i % 3) * 5, 2, hx('8a8496'))

def phone_alarm(d, x, y, t):
    j = 1 if int(t * 16) % 2 else -1
    R(d, x + j, y, 24, 42, hx('2a2a38')); d.rectangle([x - 1 + j, y - 1, x + 24 + j, y + 42], outline=INK)
    R(d, x + 2 + j, y + 4, 20, 32, hx('7fc4ff'))
    d.ellipse([x + 5 + j, y + 11, x + 19 + j, y + 25], fill=hx('f6f1e3'), outline=INK)
    d.line([(x + 12 + j, y + 18), (x + 12 + j, y + 13)], fill=INK); d.line([(x + 12 + j, y + 18), (x + 16 + j, y + 20)], fill=RED)
    for dx in (-5, 27):
        R(d, x + dx, y + 8, 2, 6, YELLOW); R(d, x + dx, y + 18, 2, 6, YELLOW)

def pillbox_week(d, x, y):
    for i, c in enumerate(['d9453b', 'e8892b', 'F7CD00', '227C4C', '3066B5', '9b6bd6', 'f29bb2']):
        R(d, x + i * 11, y, 10, 14, hx(c)); d.rectangle([x + i * 11 - 1, y - 1, x + i * 11 + 10, y + 14], outline=INK)
        R(d, x + i * 11 + 3, y + 5, 4, 4, hx('ffffff'))


def dropper(d, x, y, k=1, cap=True, col='3066B5'):
    R(d, x + 4*k, y, 6*k, 5*k, hx(col) if cap else hx('d6dde3')); d.rectangle([x + 4*k - 1, y - 1, x + 10*k, y + 5*k], outline=INK)
    d.polygon([(x + 4*k, y + 5*k), (x + 10*k, y + 5*k), (x + 14*k, y + 10*k), (x, y + 10*k)], fill=hx('eef7fa'), outline=INK)
    R(d, x, y + 10*k, 14*k + 1, 16*k, hx('eef7fa')); d.rectangle([x - 1, y + 10*k, x + 14*k + 1, y + 26*k], outline=INK)
    R(d, x, y + 14*k, 14*k + 1, 8*k, hx(col)); R(d, x + 2*k, y + 17*k, 10*k, 2*k, hx('ffffff'))

def calendar_card(d, x, y, w=30, h=30):
    R(d, x, y, w, h, hx('f6f1e3')); d.rectangle([x - 1, y - 1, x + w, y + h], outline=INK); R(d, x, y, w, 7, RED)
    for i in range(4):
        for j in range(3): R(d, x + 3 + i * 7, y + 11 + j * 6, 4, 3, hx('c9c1ae'))

def trash(d, x, y):
    d.polygon([(x, y + 6), (x + 28, y + 6), (x + 24, y + 42), (x + 4, y + 42)], fill=hx('6b737c'), outline=INK)
    R(d, x - 2, y + 1, 32, 5, hx('9aa3ad')); d.rectangle([x - 3, y, x + 30, y + 6], outline=INK); R(d, x + 10, y - 3, 9, 3, hx('9aa3ad'))
    for i in (7, 13, 19): R(d, x + i, y + 12, 2, 24, hx('4a4f63'))

def tube(d, x, y, cut=False):
    d.polygon([(x, y), (x + 30, y + 2), (x + 30, y + 12), (x, y + 14)], fill=hx('f4f4f4'), outline=INK)
    R(d, x + 6, y + 4, 16, 7, hx('227C4C')); R(d, x + 31, y + 4, 4, 6, hx('d6dde3'))
    R(d, x + 36 + (8 if cut else 0), y + 3, 6, 8, RED); d.rectangle([x + 35 + (8 if cut else 0), y + 2, x + 42 + (8 if cut else 0), y + 11], outline=INK)
    if cut:
        for i in range(-2, 18, 3): R(d, x + 14 + (i % 2), y + i, 1, 2, YELLOW)

def bag(d, x, y):
    d.polygon([(x + 4, y), (x + 32, y), (x + 36, y + 34), (x, y + 34)], fill=hx('cfe6f7'), outline=INK); R(d, x + 4, y + 3, 28, 2, RED)
    R(d, x + 3, y + 20, 30, 13, hx('6e4630'))
    for i, (a, b) in enumerate(((8, 22), (15, 27), (23, 23), (27, 29), (11, 29))): R(d, x + a, y + b, 3, 2, hx('f4f4f4') if i % 2 else YELLOW)

def esophagus(d, t, hurt=True):
    d.ellipse([34, 46, 56, 64], fill=hx('e8ad80'), outline=INK)
    R(d, 38, 62, 14, 42, hx('d9786a')); d.rectangle([37, 62, 52, 104], outline=INK); R(d, 42, 62, 6, 42, hx('f0a090'))
    d.ellipse([32, 100, 62, 120], fill=hx('c96a5e'), outline=INK)
    y = 80 + int(math.sin(t * 5) * 1)
    pill(d, 45, y, hx('f4f4f4'), 1)
    if hurt and int(t * 4) % 2 == 0:
        d.ellipse([34, y - 8, 56, y + 8], outline=RED, width=2)

def suitcase(d, x, y):
    R(d, x + 11, y - 7, 14, 4, hx('6e4630')); R(d, x + 11, y - 4, 3, 5, hx('6e4630')); R(d, x + 22, y - 4, 3, 5, hx('6e4630'))
    R(d, x, y, 36, 28, hx('b07a52')); d.rectangle([x - 1, y - 1, x + 36, y + 28], outline=INK); R(d, x, y + 9, 36, 3, hx('8b5a3c'))
    R(d, x + 15, y + 8, 6, 5, YELLOW)

def ticket(d, x, y):
    R(d, x, y, 30, 15, hx('f6f1e3')); d.rectangle([x - 1, y - 1, x + 30, y + 15], outline=INK); R(d, x, y, 8, 15, BLUE)
    for i in range(3): R(d, x + 11, y + 3 + i * 4, 15 - i * 3, 2, hx('8a8496'))

def car_sun(d, t):
    for a in range(8):
        ang = a * math.pi / 4 + t * .5
        d.line([(70 + math.cos(ang) * 11, 56 + math.sin(ang) * 11), (70 + math.cos(ang) * 17, 56 + math.sin(ang) * 17)], fill=YELLOW, width=2)
    d.ellipse([61, 47, 79, 65], fill=YELLOW, outline=INK)
    d.polygon([(8, 108), (8, 96), (18, 94), (28, 82), (56, 82), (66, 94), (80, 97), (80, 108)], fill=RED, outline=INK)
    R(d, 30, 85, 11, 9, hx('cfe6f7')); R(d, 44, 85, 11, 9, hx('cfe6f7'))
    for cx in (22, 66):
        d.ellipse([cx - 7, 102, cx + 7, 116], fill=INK); d.ellipse([cx - 3, 106, cx + 3, 112], fill=hx('9aa3ad'))

def lying(im, x, y, t):
    spr = sprite(RAKA, 'lie').rotate(90, expand=True, resample=Image.NEAREST)
    im.alpha_composite(spr, (x, y + (1 if int(t * 2) % 2 else 0)))

def big_letter(big, vt, at, ch, y=520, col=YELLOW):
    if vt > at: tstroke(ImageDraw.Draw(big), (540, y), ch, font(F_TITLE, int(190 * max(.2, min(1.0, pop(vt, at, .3))))), col, 12, 'mm')

# ---------------- perakit & keluaran ----------------
def build(scene_fns, vo_bounds, total):
    B = [0] + [b + O for b in vo_bounds] + [total]
    scenes = [(B[i], B[i + 1], scene_fns[i]) for i in range(len(scene_fns))]
    def frame(t):
        if _SC[0] is None: _SC[0] = R2._mk_scan()
        for a, b, fn in scenes:
            if a <= t < b:
                lt = t - a; img = fn(t, lt).convert('RGBA')
                if a > 0 and lt < .2: img = wipe(img, 1 - lt / .2, True)
                if b < total and b - t < .2: img = wipe(img, 1 - (b - t) / .2, False)
                if t > total - .6: img = ImageEnhance.Brightness(img).enhance(max(0, (total - t) / .6))
                img = Image.alpha_composite(img, _SC[0]); brand_tag(img); return img.convert('RGB')
        return Image.new('RGB', (FW, FH))
    return frame

def thumbnail(path, world, top, bottom, accent=RED):
    """Cover 1080x1920. Teks diletakkan di tengah agar aman saat dipotong grid profil."""
    big = view(world)
    dim = Image.new('RGBA', big.size, (8, 8, 20, 70)); big = Image.alpha_composite(big, dim)
    dr = ImageDraw.Draw(big)
    def block(lines, y, col, bg):
        size = min(100, int(940 / max(len(s) for s in lines)))
        h = int(len(lines) * size * 1.45) + 40
        dr.rectangle([34, y - 6, 1046, y + h + 6], fill=INK); dr.rectangle([40, y, 1040, y + h], fill=bg)
        for i, s in enumerate(lines):
            tstroke(dr, (540, y + 20 + size * .72 + i * size * 1.45), s, font(F_TITLE, size), col, 9, 'mm')
    block(top, 360, (255, 255, 255), NAVY)
    block(bottom, 1330, YELLOW, accent)
    if _SC[0] is None: _SC[0] = R2._mk_scan()
    big = Image.alpha_composite(big, _SC[0]); brand_tag(big)
    big.convert('RGB').save(path, quality=92)

def main(frame, total, cover):
    if sys.argv[1] == 'stills':
        out = os.environ.get('STILLS', '.'); tag = os.environ.get('TAG', 'x')
        for tt in map(float, sys.argv[2:]): frame(tt).save(f"{out}/{tag}_{tt:05.2f}.png")
        return
    if sys.argv[1] == 'cover':
        cover(sys.argv[2]); return
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{FW}x{FH}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'h264_qsv', '-preset', 'slower', '-global_quality', '18', '-pix_fmt', 'nv12', sys.argv[1]], stdin=subprocess.PIPE)
    n = int(total * FPS)
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
        if i % 300 == 0: print(i, '/', n, flush=True)
    p.stdin.close()
    if p.wait() != 0: raise SystemExit('ffmpeg gagal')
    print('done')
