#!/usr/bin/env python3
"""Episode 9 - Obat sirup anak: jangan pakai sendok makan."""
from eplib import *
TOTAL = 52.4

def kid_sprite(im, x, feet, k, shirt='Y'):
    kid = sprite(RAKA, 'kid' + shirt + str(k), {'R': shirt, 'r': 'x' if shirt == 'Y' else 'b', 'q': shirt})
    kid = kid.resize((int(kid.width * k), int(kid.height * k)), Image.NEAREST)
    im.paste(kid, (int(x), int(feet - kid.height + 2)), kid)

def s1(t, lt):
    vt = t - O
    im, d = kitchen(t)
    person(im, JAMU, 8, 116, t, talk=vt < 3.4, seed=3)
    kid_sprite(im, 66, 116, .62)
    sp(im, BOTTLE, 'sir', 30, 62, {'C': 'O'}, k=2)
    spoon_big(d, 42, 88, 1.0, liquid=vt > 1.66)
    if 1.7 < vt < 3.6:
        for i in range(3): R(d, 45, 76 + int((t * 40 + i * 6) % 12), 2, 3, hx('e8892b'))
    big = view(im, shake=(4 if 4.4 < vt < 4.75 else 0), t=t)
    txt(big, vt, 0.0, "OBAT SIRUP ANAK", 330, 58)
    txt(big, vt, 1.66, "PAKAI SENDOK MAKAN?", 440, 48, YELLOW)
    if vt > 4.4: stamp(big, 540, 1560, "BISA SALAH DOSIS", 50, RED, -5, shake=(8 if vt < 4.8 else 0))
    return big

def s2(t, lt):
    vt = t - O
    im, d = bench(t)
    for i, (k, y) in enumerate(((.8, 52), (1.3, 68), (1.9, 88))):
        if vt > 6.06 + i * .45: spoon_big(d, 10 + i * 6, y, k)
    big = view(im)
    txt(big, vt, 6.06, "UKURAN SENDOK", 330, 60)
    txt(big, vt, 7.32, "BERBEDA-BEDA", 440, 60, YELLOW)
    chip(big, 300, 1450, "BISA KURANG", ORG, vt, 8.44, 34)
    chip(big, 780, 1450, "BISA LEBIH", RED, vt, 9.5, 34)
    return big

def s3(t, lt):
    vt = t - O
    im, d = bench(t)
    cup_measure(d, 6, 116, 20, 26, .5); syringe_up(d, 70, 114, .5, 28); spoon_big(d, 32, 128, 1.0)
    big = view(im)
    txt(big, vt, 11.38, "PAKAI ALAT TAKAR", 330, 56, GRN)
    txt(big, vt, 12.22, "DARI KEMASAN", 430, 56)
    check_row(big, vt - 13.9, 540, "SENDOK TAKAR", "bukan sendok dapur", GREEN)
    check_row(big, vt - 15.02, 730, "GELAS TAKAR", "lihat garis ukurnya", GREEN)
    check_row(big, vt - 16.24, 920, "PIPET", "untuk tetes dan sirup", GREEN)
    check_row(big, vt - 16.98, 1110, "SPUIT ORAL", "tanpa jarum", GREEN)
    if vt > 18.36:
        dr = ImageDraw.Draw(big); dr.rectangle([60, 1320, 1020, 1500], fill=INK); dr.rectangle([70, 1330, 1010, 1490], fill=NAVY)
    txt(big, vt, 18.36, "TIDAK ADA?", 1375, 46)
    txt(big, vt, 19.54, "MINTA KE APOTEKER", 1450, 44, YELLOW)
    return big

def s4(t, lt):
    vt = t - O
    im, d = bench(t)
    if vt > 24.38:
        syringe_up(d, 18, 74, .08, 40); syringe_up(d, 62, 74, .8, 40)
    big = view(im, shake=(4 if 25.76 < vt < 26.1 else 0), t=t)
    txt(big, vt, 21.12, "BACA ANGKANYA", 330, 58)
    txt(big, vt, 22.18, "DALAM mL", 440, 70, YELLOW)
    if vt > 24.38: chip(big, 276, 710, "0,5 mL", hx('3066B5'), vt, 24.38, 52)
    if vt > 26.48: chip(big, 804, 710, "5 mL", ORG, vt, 26.48, 52)
    if vt > 25.76: stamp(big, 540, 1560, "BEDA JAUH!", 76, RED, -6, shake=(8 if vt < 26.2 else 0))
    return big

def s5(t, lt):
    vt = t - O
    im, d = bench(t)
    cup_measure(d, 46, 62, 30, 44, .55)
    lvl = 62 + 44 - int(40 * .55) - 1
    d.ellipse([6, lvl - 7, 24, lvl + 7], fill=hx('f6f1e3'), outline=INK); d.ellipse([13, lvl - 4, 21, lvl + 4], fill=hx('3066B5'), outline=INK); R(d, 16, lvl - 1, 2, 2, INK)
    for x in range(26, 46, 4): R(d, x, lvl, 2, 1, YELLOW)
    if vt > 30.66: im = light(im, (1, 1, 1), [(45, 30, 60, .55, (1, .95, .6))])
    big = view(im)
    txt(big, vt, 27.52, "LIHAT GARISNYA", 330, 56)
    txt(big, vt, 29.22, "SEJAJAR MATA", 440, 62, YELLOW)
    txt(big, vt, 30.66, "DI TEMPAT TERANG", 1520, 52, GRN)
    return big

def s6(t, lt):
    vt = t - O
    im, d = bench(t)
    kid_sprite(im, 12, 82, .9, 'P'); kid_sprite(im, 56, 82, .6, 'Y')
    big = view(im)
    txt(big, vt, 32.24, "DOSIS ANAK", 330, 62)
    txt(big, vt, 33.56, "IKUT BERAT & USIA", 440, 52, YELLOW)
    mark_row(big, vt - 35.7, 1110, "SAMAKAN DOSIS", "dengan kakaknya", RED, 'x')
    mark_row(big, vt - 37.96, 1300, "TAMBAH DOSIS", "supaya cepat sembuh", RED, 'x')
    return big

def s7(t, lt):
    vt = t - O
    big = apotek_scene(t, vt, 44.06)
    txt(big, vt, 40.68, "RAGU TAKARAN", 330, 56)
    txt(big, vt, 41.66, "SI KECIL?", 430, 62, YELLOW)
    txt(big, vt, 42.74, "BAWA OBATNYA", 1360, 54)
    txt(big, vt, 44.06, "TANYA", 1470, 54)
    txt(big, vt, 44.28, "APOTEKER KAMI", 1570, 58, GRN)
    return big

def s8(t, lt):
    return cta(lt, t - O, 46.94)

frame = build([s1, s2, s3, s4, s5, s6, s7, s8], [5.55, 10.7, 20.5, 27.15, 31.8, 40.25, 46.5], TOTAL)

def cover(path):
    im, d = kitchen(1.0)
    person(im, JAMU, 6, 112, 1.0, bob=False); kid_sprite(im, 66, 112, .65)
    sp(im, BOTTLE, 'sir', 30, 62, {'C': 'O'}, k=2); spoon_big(d, 38, 88, 1.4)
    thumbnail(path, im, ["SENDOK", "MAKAN?"], ["BUKAN", "TAKARAN OBAT"])

if __name__ == '__main__':
    main(frame, TOTAL, cover)
