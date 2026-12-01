#!/usr/bin/env python3
"""Episode 13 - Buang obat sisa dengan benar."""
from eplib import *
VO = "vo/vo_buang.wav"; TOTAL = 47.8
BOUNDS = [5.55, 11.4, 21.6, 26.6, 30.55, 34.8, 38.8, 42.55]
EVENTS = [('popx',1.72,.45),('buzz',3.6,.3),('ding',6.58,.3),('popx',7.2,.35),('popx',7.9,.35),('popx',8.44,.35),
          ('blip',15.88,.35),('blip',17.42,.35),('blip',19.68,.35),('ding',20.88,.3),('blip',23.1,.35),('blip',23.92,.35),('thud',25.42,.5),
          ('tear',28.1,.5),('blip',29.38,.35),('tear',30.98,.45),('tear',32.58,.45),('popx',35.6,.35),('popx',36.26,.35),('popx',37.16,.35),
          ('sparkle',39.98,.4),('jingle',42.82,.45)]

def s1(t, lt):
    vt = t - O
    im, d = bench(t); trash(d, 12, 82)
    if vt > 1.72:
        for i in range(4):
            y = 52 + int(((vt - 1.72) * 34 + i * 9) % 38); pill(d, 20 + i * 5, y, hx(['f4f4f4', 'F7CD00', 'd9453b', 'f4f4f4'][i]), 1)
    if vt > 2.98: person(im, RAKA, max(46, 90 - int((vt - 2.98) * 30)), 122, t, walk=vt < 4.4, flip=True, seed=3)
    big = view(im, shake=(4 if 3.6 < vt < 3.95 else 0), t=t)
    txt(big, vt, 0.0, "OBAT RUSAK ATAU", 330, 58)
    txt(big, vt, 0.78, "KEDALUWARSA", 440, 66, YELLOW)
    txt(big, vt, 1.72, "LANGSUNG DIBUANG?", 1540, 50)
    if vt > 3.6: stamp(big, 540, 1640, "BISA DISALAHGUNAKAN", 40, RED, -5, shake=(8 if vt < 4.0 else 0))
    return big

def s2(t, lt):
    vt = t - O
    im, d = apotek_ext(t, day=True)
    big = view(im)
    ImageDraw.Draw(big).rectangle([0, 262, 1080, 520], fill=(16, 20, 32, 235))
    txt(big, vt, 5.96, "PALING AMAN:", 330, 60)
    txt(big, vt, 6.58, "KEMBALIKAN", 440, 66, YELLOW)
    chip(big, 540, 1290, "APOTEK", GREEN, vt, 7.2, 42)
    chip(big, 300, 1400, "KLINIK", hx('3066B5'), vt, 7.9, 38)
    chip(big, 750, 1400, "PUSKESMAS", hx('3066B5'), vt, 8.44, 38)
    txt(big, vt, 8.96, "YANG MENERIMA", 1520, 50)
    txt(big, vt, 10.12, "DIMUSNAHKAN BENAR", 1620, 48, GRN)
    return big

def s3(t, lt):
    vt = t - O
    im, d = bench(t)
    if vt > 19.68: bag(d, 28, 116)
    elif vt > 14.34: pill(d, 30, 120, hx('f4f4f4'), 2); pill(d, 52, 124, hx('F7CD00'), 2)
    big = view(im)
    txt(big, vt, 11.86, "KALAU DI RUMAH", 330, 58, YELLOW)
    txt(big, vt, 14.34, "TABLET & KAPSUL", 440, 54)
    ok(big, vt - 15.88, 560, "KELUARKAN", "dari kemasannya")
    ok(big, vt - 17.42, 750, "CAMPUR", "dengan tanah atau ampas kopi")
    ok(big, vt - 19.68, 940, "TUTUP RAPAT", "dalam plastik")
    ok(big, vt - 20.88, 1130, "BARU BUANG", "ke tempat sampah")
    return big

def s4(t, lt):
    vt = t - O
    im, d = bench(t); sp(im, BOTTLE, 'sir', 33, 108, {'C': 'O'}, k=3)
    if vt > 23.92:
        for i in range(5): R(d, 64 + i * 2, 108 + int((t * 30 + i * 7) % 24), 2, 3, hx('7fc4ff'))
    big = view(im, shake=(4 if 25.42 < vt < 25.7 else 0), t=t)
    txt(big, vt, 22.08, "OBAT SIRUP", 330, 70, YELLOW)
    ok(big, vt - 23.1, 520, "ENCERKAN", "dengan air")
    ok(big, vt - 23.92, 710, "TUANG", "ke saluran pembuangan")
    ok(big, vt - 25.42, 900, "RUSAK BOTOLNYA", "lalu buang")
    return big

def s5(t, lt):
    vt = t - O
    im, d = bench(t); tube(d, 22, 74, cut=vt > 28.1)
    big = view(im)
    txt(big, vt, 27.02, "SALEP & KRIM", 330, 66, YELLOW)
    ok(big, vt - 28.1, 1180, "GUNTING TUBENYA", "supaya tidak dipakai lagi")
    ok(big, vt - 29.38, 1370, "PISAHKAN TUTUP", "buang terpisah")
    return big

def s6(t, lt):
    vt = t - O
    im, d = bench(t); sp(im, MEDBOX, 'mb', 27, 66, {'C': 'P'}, k=3)
    if vt > 32.58:
        for i in range(0, 30, 4): R(d, 44 + (i // 4) % 2 * 2, 62 + i, 2, 3, YELLOW)
    big = view(im)
    txt(big, vt, 30.98, "LEPAS SEMUA LABEL", 330, 52, YELLOW)
    ok(big, vt - 32.58, 1200, "SOBEK KOTAKNYA", "gunting juga bungkusnya")
    return big

def s7(t, lt):
    vt = t - O
    im, d = scanlab(t)
    big = view(im)
    txt(big, vt, 35.24, "PUNYA CARA", 330, 62)
    txt(big, vt, 35.6, "KHUSUS", 440, 70, RED)
    ask(big, vt - 35.6, 640, "OBAT SEMPROT", "tanyakan dulu")
    ask(big, vt - 36.26, 850, "INHALER", "tanyakan dulu")
    ask(big, vt - 36.98, 1060, "JARUM SUNTIK", "tanyakan dulu")
    return big

def s8(t, lt):
    vt = t - O
    big = apotek_scene(t, vt, 39.98)
    txt(big, vt, 39.24, "TANYAKAN DULU", 330, 58, YELLOW)
    txt(big, vt, 39.98, "KE", 1450, 54)
    txt(big, vt, 39.98, "APOTEKER KAMI", 1550, 58, GRN)
    return big

def s9(t, lt): return cta(lt, t - O, 42.82, "BIJAK PAKAI,", "BIJAK BUANG.")

frame = build([s1, s2, s3, s4, s5, s6, s7, s8, s9], BOUNDS, TOTAL)

def cover(path):
    im, d = bench(1.0); trash(d, 30, 78); pill(d, 24, 70, hx('F7CD00'), 2); pill(d, 62, 66, hx('d9453b'), 2); sp(im, MEDBOX, 'mb', 60, 88, {'C': 'P'}, k=2)
    thumbnail(path, im, ["OBAT", "LAMA?"], ["JANGAN ASAL", "DIBUANG"])

if __name__ == '__main__':
    main(frame, TOTAL, cover)
