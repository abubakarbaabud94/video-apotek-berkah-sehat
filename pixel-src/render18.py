#!/usr/bin/env python3
"""Episode 16 - Minum obat sambil rebahan: boleh?"""
from eplib import *
VO = "vo/vo_rebah.wav"; TOTAL = 49.8
BOUNDS = [5.55, 10.45, 16.9, 22.15, 28.5, 34.5, 39.45, 44.55]
EVENTS = [('popx',2.66,.45),('blip',4.58,.3),('thud',5.9,.55),('buzz',7.92,.3),('popx',11.56,.35),('popx',14.06,.35),('popx',15.08,.35),('popx',15.98,.35),
          ('buzz',18.38,.2),('buzz',19.62,.2),('buzz',20.92,.2),('ding',24.0,.35),('blip',26.08,.35),('buzz',27.5,.25),('blip',30.72,.3),('ding',32.44,.3),
          ('buzz',34.96,.25),('buzz',36.26,.25),('buzz',37.08,.25),('thud',38.06,.5),('sparkle',42.28,.4),('jingle',44.92,.45)]

def s1(t, lt):
    vt = t - O
    im, d = bedroom(t); lying(im, 12, 62, t)
    if vt > 2.66: glass(d, 60, 100, hx('7fc4ff'), 1); pill(d, 72, 94, hx('f4f4f4'), 1)
    big = view(im, zoom=1.0)
    txt(big, vt, 0.0, "SUDAH REBAHAN", 330, 62)
    txt(big, vt, 1.32, "MALAS BANGUN", 440, 62, YELLOW)
    txt(big, vt, 2.66, "OBAT + SETEGUK AIR?", 1480, 48)
    txt(big, vt, 4.58, "PERNAH BEGITU?", 1590, 56, YELLOW)
    return big

def s2(t, lt):
    vt = t - O
    im, d = scanlab(t); esophagus(d, t, hurt=vt > 7.92)
    big = view(im, shake=(4 if 5.9 < vt < 6.25 else 0), t=t)
    txt(big, vt, 5.9, "HATI-HATI!", 330, 74, RED)
    txt(big, vt, 7.06, "SEBAGIAN OBAT BISA", 450, 48)
    txt(big, vt, 7.92, "MELUKAI KERONGKONGAN", 1520, 46, YELLOW)
    txt(big, vt, 9.4, "KALAU AIRNYA KURANG", 1620, 46)
    return big

def s3(t, lt):
    vt = t - O
    im, d = scanlab(t)
    big = view(im)
    txt(big, vt, 10.84, "MISALNYA:", 360, 70, YELLOW)
    ask(big, vt - 11.56, 560, "DOKSISIKLIN", "antibiotik tertentu")
    ask(big, vt - 14.06, 770, "OBAT TULANG", "ikuti aturan khususnya")
    ask(big, vt - 15.08, 980, "TABLET KALIUM", "minum dengan cukup air")
    ask(big, vt - 15.98, 1190, "VITAMIN C", "bentuk tablet")
    return big

def s4(t, lt):
    vt = t - O
    im, d = bench(t); person(im, RAKA, 37, 142, t, sick=True, seed=3)
    big = view(im)
    txt(big, vt, 17.32, "KELUHANNYA", 330, 66, YELLOW)
    no(big, vt - 18.38, 520, "NYERI MENELAN", "terasa sakit")
    no(big, vt - 19.62, 710, "PANAS DI DADA", "rasa terbakar")
    no(big, vt - 20.92, 900, "SAKIT TENGGOROKAN", "perlu diwaspadai")
    return big

def s5(t, lt):
    vt = t - O
    im, d = bench(t); person(im, RAKA, 20, 134, t, happy=True, seed=3); glass(d, 62, 132, hx('7fc4ff'), 2)
    big = view(im)
    txt(big, vt, 22.6, "JADI, CARANYA:", 330, 58, GRN)
    ok(big, vt - 24.0, 470, "DUDUK TEGAK", "atau berdiri")
    ok(big, vt - 26.08, 660, "AIR CUKUP", "jangan cuma seteguk")
    no(big, vt - 27.5, 850, "LANGSUNG BARING", "beri jeda dulu")
    return big

def s6(t, lt):
    vt = t - O
    im, d = bench(t); clock(d, 45, 78, vt, 28.9)
    big = view(im)
    txt(big, vt, 28.9, "BEBERAPA OBAT", 330, 58)
    txt(big, vt, 30.04, "PUNYA ATURAN KHUSUS", 440, 48, YELLOW)
    txt(big, vt, 30.72, "BERAPA LAMA TEGAK", 1350, 50)
    txt(big, vt, 32.44, "IKUTI PETUNJUKNYA", 1470, 52, GRN)
    txt(big, vt, 33.6, "ATAU TANYAKAN", 1580, 54, GRN)
    return big

def s7(t, lt):
    vt = t - O
    im, d = scanlab(t)
    big = view(im)
    txt(big, vt, 34.96, "WASPADA", 360, 74, RED)
    no(big, vt - 34.96, 560, "SULIT MENELAN", "jangan dibiarkan")
    no(big, vt - 36.26, 770, "NYERI TERUS", "tidak membaik")
    no(big, vt - 37.08, 980, "MUNTAH DARAH", "tanda bahaya")
    if vt > 38.06: stamp(big, 540, 1380, "SEGERA KE DOKTER", 50, RED, -5, shake=(8 if vt < 38.45 else 0))
    return big

def s8(t, lt):
    vt = t - O
    big = apotek_scene(t, vt, 42.04)
    txt(big, vt, 39.82, "CARA MINUM", 330, 62)
    txt(big, vt, 40.82, "OBATMU YANG BENAR?", 430, 50, YELLOW)
    txt(big, vt, 42.04, "TANYA", 1450, 56)
    txt(big, vt, 42.28, "APOTEKER KAMI", 1550, 58, GRN)
    return big

def s9(t, lt): return cta(lt, t - O, 44.92, "DUDUK DULU,", "BARU MINUM.")

frame = build([s1, s2, s3, s4, s5, s6, s7, s8, s9], BOUNDS, TOTAL)

def cover(path):
    im, d = bedroom(1.0); lying(im, 12, 62, 0.0); pill(d, 50, 103, hx('f4f4f4'), 1); glass(d, 66, 106, hx('7fc4ff'), 1)
    thumbnail(path, im, ["MINUM OBAT", "SAMBIL REBAHAN?"], ["DUDUK", "DULU"])

if __name__ == '__main__':
    main(frame, TOTAL, cover)
