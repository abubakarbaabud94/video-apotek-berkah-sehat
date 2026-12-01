#!/usr/bin/env python3
"""Episode 15 - Jamu pegal linu cespleng? Waspada obat kimia."""
from eplib import *
VO = "vo/vo_jamu.wav"; TOTAL = 49.2
BOUNDS = [5.25, 11.15, 17.9, 24.55, 32.9, 39.25, 42.85]
EVENTS = [('popx',1.36,.45),('thud',3.76,.55),('buzz',8.12,.3),('blip',9.64,.35),('buzz',13.86,.25),('buzz',15.76,.25),('buzz',16.84,.25),
          ('thud',20.24,.45),('buzz',21.86,.25),('buzz',23.18,.25),('blip',26.48,.35),('blip',28.18,.35),('blip',30.08,.35),('ding',31.76,.35),
          ('ding',35.4,.3),('buzz',36.38,.25),('ding',37.7,.3),('sparkle',40.58,.4),('jingle',43.3,.45)]

def jamu_bottle(im, x, y, k=3):
    sp(im, BOTTLE, 'jamu', x, y, {'C': 'N'}, k=k)

def s1(t, lt):
    vt = t - O
    im, d = bench(t); jamu_bottle(im, 12, 66)
    person(im, RAKA, 56, 112, t, happy=1.36 < vt < 3.76, sick=vt < 1.36, seed=2)
    if vt > 3.76: d.text((60, 62), "?", fill=RED, font=font(F_TITLE, 16))
    big = view(im, shake=(4 if 3.76 < vt < 4.1 else 0), t=t)
    txt(big, vt, 0.0, "JAMU PEGAL LINU", 330, 56)
    txt(big, vt, 1.36, "NYERI LANGSUNG HILANG?", 440, 44, YELLOW)
    if vt > 3.76: stamp(big, 540, 1560, "PATUT DICURIGAI", 56, RED, -6, shake=(8 if vt < 4.15 else 0))
    return big

def s2(t, lt):
    vt = t - O
    im, d = scanlab(t); jamu_bottle(im, 30, 64)
    if vt > 8.12:
        a = ease((vt - 8.12) / .6)
        for i, (px, py) in enumerate(((14, 96), (72, 90), (18, 70))):
            pill(d, int(45 + (px - 45) * a), int(86 + (py - 86) * a), hx(['f4f4f4', 'd9453b', 'F7CD00'][i]), 1)
    big = view(im)
    txt(big, vt, 5.72, "BPOM BERULANG KALI", 330, 48)
    txt(big, vt, 6.86, "MENEMUKAN HERBAL", 430, 52)
    txt(big, vt, 8.12, "DICAMPUR", 1440, 60, YELLOW)
    txt(big, vt, 8.54, "BAHAN KIMIA OBAT", 1540, 54, RED)
    txt(big, vt, 9.64, "TANPA DITULIS DI LABEL", 1640, 42)
    return big

def s3(t, lt):
    vt = t - O
    im, d = scanlab(t); jamu_bottle(im, 33, 54)
    big = view(im)
    txt(big, vt, 11.64, "PRODUK PEGAL LINU", 330, 52)
    txt(big, vt, 13.2, "PERNAH DITEMUKAN:", 430, 48, YELLOW)
    no(big, vt - 13.86, 960, "DEKSAMETASON", "obat keras")
    no(big, vt - 15.76, 1150, "PREDNISOLON", "obat keras")
    no(big, vt - 16.84, 1340, "OBAT ANTINYERI", "tanpa ditulis di kemasan")
    return big

def s4(t, lt):
    vt = t - O
    im, d = scanlab(t)
    pulse = .5 + .5 * math.sin(vt * 8)
    im = light(im, (.85, .85, .85), [(45, 50, 70, .4 * pulse, (1.0, .1, .1))])
    big = view(im)
    txt(big, vt, 18.3, "DIMINUM TANPA", 330, 58)
    txt(big, vt, 18.98, "PENGAWASAN?", 440, 62, RED)
    no(big, vt - 20.24, 660, "GINJAL", "bisa rusak")
    no(big, vt - 21.4, 870, "LAMBUNG", "bisa berdarah")
    no(big, vt - 23.18, 1080, "WAJAH", "jadi bulat membengkak")
    return big

def s5(t, lt):
    vt = t - O
    im, d = bench(t)
    big = view(im)
    txt(big, vt, 25.02, "CIRI YANG PATUT", 330, 56)
    txt(big, vt, 25.72, "DIWASPADAI", 440, 64, YELLOW)
    ask(big, vt - 26.48, 620, "TERLALU CEPAT", "efeknya langsung terasa")
    ask(big, vt - 28.18, 830, "SEMBUHKAN SEGALA", "klaim berlebihan")
    ask(big, vt - 30.08, 1040, "IZIN TIDAK JELAS", "nomor izin edar meragukan")
    if vt > 31.76: stamp(big, 540, 1440, "SELALU CEK KLIK", 52, GREEN, -5, shake=(6 if vt < 32.1 else 0))
    return big

def s6(t, lt):
    vt = t - O
    im, d = bench(t); person(im, RAKA, 37, 142, t, sick=True, seed=4); jamu_bottle(im, 8, 112, 2)
    big = view(im)
    txt(big, vt, 33.36, "SUDAH LAMA MINUM?", 330, 52, YELLOW)
    ok(big, vt - 35.4, 520, "JANGAN PANIK", "tetap tenang")
    no(big, vt - 36.38, 710, "ASAL BERHENTI", "jangan stop mendadak")
    ok(big, vt - 37.7, 900, "KONSULTASI", "ke dokter dulu")
    return big

def s7(t, lt):
    vt = t - O
    big = apotek_scene(t, vt, 40.58)
    txt(big, vt, 39.76, "BAWA KEMASANNYA", 330, 54, YELLOW)
    txt(big, vt, 40.44, "KE", 1450, 54)
    txt(big, vt, 40.58, "APOTEKER KAMI", 1550, 58, GRN)
    return big

def s8(t, lt): return cta(lt, t - O, 43.3, "SEHAT BUTUH BUKTI,", "BUKAN CUMA CEPAT.")

frame = build([s1, s2, s3, s4, s5, s6, s7, s8], BOUNDS, TOTAL)

def cover(path):
    im, d = bench(1.0); jamu_bottle(im, 12, 66); person(im, RAKA, 56, 110, 1.0, happy=True, bob=False)
    d.text((60, 62), "?", fill=RED, font=font(F_TITLE, 16))
    thumbnail(path, im, ["JAMU LANGSUNG", "CESPLENG?"], ["PATUT", "DICURIGAI"])

if __name__ == '__main__':
    main(frame, TOTAL, cover)
