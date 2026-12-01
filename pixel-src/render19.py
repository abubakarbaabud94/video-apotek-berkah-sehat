#!/usr/bin/env python3
"""Episode 17 - Mau liburan akhir tahun? Siapkan obatmu."""
from eplib import *
VO = "vo/vo_libur.wav"; TOTAL = 43.8
BOUNDS = [3.7, 8.9, 13.0, 19.25, 25.5, 28.05, 33.35, 38.3]
EVENTS = [('blip',0.0,.3),('blip',1.08,.3),('buzz',2.18,.25),('blip',4.46,.35),('ding',7.1,.35),('blip',9.72,.35),('popx',10.68,.35),
          ('ding',13.78,.35),('buzz',15.28,.25),('ding',18.06,.3),('tear',19.9,.4),('popx',22.92,.35),('buzz',26.0,.3),
          ('blip',30.54,.35),('blip',31.46,.35),('blip',32.14,.35),('blip',32.66,.35),('sparkle',35.92,.4),('jingle',38.6,.45)]

def s1(t, lt):
    vt = t - O
    im, d = bench(t); suitcase(d, 10, 72)
    if vt < 3.0: ticket(d, 54, 80)
    if vt > 2.18: sp(im, MEDBOX, 'mb', 54, 106, {'C': 'P'}, k=2); d.text((64, 92), "?", fill=RED, font=font(F_TITLE, 12))
    big = view(im)
    txt(big, vt, 0.0, "TIKET SUDAH", 330, 66)
    txt(big, vt, 1.08, "KOPER SUDAH", 440, 66)
    txt(big, vt, 2.18, "OBAT RUTINMU?", 1560, 60, YELLOW)
    return big

def s2(t, lt):
    vt = t - O
    im, d = bench(t); calendar_card(d, 8, 66, 34, 32); sp(im, MEDBOX, 'mb', 48, 70, {'C': 'P'}, k=3)
    big = view(im)
    txt(big, vt, 4.1, "BAWA OBAT", 330, 66)
    txt(big, vt, 4.74, "SECUKUPNYA", 440, 66, YELLOW)
    txt(big, vt, 5.78, "SELAMA PERJALANAN", 1380, 50)
    chip(big, 540, 1520, "+ CADANGAN", GREEN, vt, 7.1, 46)
    txt(big, vt, 7.82, "KALAU PULANG MOLOR", 1640, 44)
    return big

def s3(t, lt):
    vt = t - O
    im, d = bench(t); sp(im, MEDBOX, 'mb', 8, 66, {'C': 'P'}, k=3); sp(im, BOTTLE, 'sir', 58, 62, {'C': 'O'}, k=3)
    big = view(im)
    txt(big, vt, 9.28, "SIMPAN DALAM", 330, 58)
    txt(big, vt, 9.92, "KEMASAN ASLI", 440, 64, YELLOW)
    txt(big, vt, 10.68, "YANG ADA LABELNYA", 1450, 50)
    txt(big, vt, 11.62, "BIAR TIDAK TERTUKAR", 1560, 46, GRN)
    return big

def s4(t, lt):
    vt = t - O
    im, d = bench(t); suitcase(d, 27, 56)
    big = view(im)
    txt(big, vt, 13.46, "TARUH DI MANA?", 330, 58, YELLOW)
    ok(big, vt - 13.78, 1120, "TAS JINJING", "yang kamu bawa sendiri")
    no(big, vt - 15.28, 1310, "KOPER BAGASI", "bisa terlambat sampai")
    txt(big, vt, 18.06, "OBATMU TETAP AMAN", 1600, 48, GRN)
    return big

def s5(t, lt):
    vt = t - O
    im, d = bench(t); paper_sheet(d, 22, 60, 44, 54, 8)
    big = view(im)
    txt(big, vt, 19.68, "BAWA SALINAN RESEP", 330, 50)
    txt(big, vt, 21.38, "+ NAMA GENERIK", 440, 56, YELLOW)
    txt(big, vt, 22.92, "KE LUAR NEGERI?", 1480, 54)
    txt(big, vt, 23.9, "CEK ATURAN NEGARANYA", 1590, 44, GRN)
    return big

def s6(t, lt):
    vt = t - O
    im, d = apotek_ext(t, day=True)
    im = Image.new('RGBA', (W, H), hx('f2b15a')); d = ImageDraw.Draw(im); R(d, 0, 112, W, H - 112, hx('6f6a78')); R(d, 0, 112, W, 2, INK)
    car_sun(d, t)
    big = view(im)
    txt(big, vt, 26.0, "JANGAN TINGGALKAN", 330, 52)
    txt(big, vt, 26.68, "OBAT DI MOBIL", 440, 58, YELLOW)
    if vt > 27.48: stamp(big, 540, 1560, "PANAS!", 90, RED, -6, shake=(8 if vt < 27.9 else 0))
    return big

def s7(t, lt):
    vt = t - O
    im, d = bench(t)
    big = view(im)
    txt(big, vt, 28.34, "PERLENGKAPAN", 330, 60)
    txt(big, vt, 29.38, "DASAR", 440, 70, YELLOW)
    ok(big, vt - 30.54, 600, "OBAT DEMAM", "sesuai kebutuhan")
    ok(big, vt - 31.46, 790, "ORALIT", "untuk diare")
    ok(big, vt - 32.14, 980, "PLESTER", "untuk luka kecil")
    ok(big, vt - 32.66, 1170, "ANTISEPTIK", "pembersih luka")
    return big

def s8(t, lt):
    vt = t - O
    big = apotek_scene(t, vt, 35.92)
    txt(big, vt, 33.78, "SIAPKAN BEKAL", 330, 56)
    txt(big, vt, 34.66, "OBAT LIBURANMU", 430, 54, YELLOW)
    txt(big, vt, 35.42, "BERSAMA", 1450, 56)
    txt(big, vt, 35.92, "APOTEKER KAMI", 1550, 58, GRN)
    return big

def s9(t, lt): return cta(lt, t - O, 38.6, "LIBURAN TENANG,", "OBAT TERJAGA.")

frame = build([s1, s2, s3, s4, s5, s6, s7, s8, s9], BOUNDS, TOTAL)

def cover(path):
    im, d = bench(1.0); suitcase(d, 10, 72); ticket(d, 54, 66); sp(im, MEDBOX, 'mb', 54, 88, {'C': 'P'}, k=2)
    thumbnail(path, im, ["MAU", "LIBURAN?"], ["OBAT JANGAN", "KETINGGALAN"])

if __name__ == '__main__':
    main(frame, TOTAL, cover)
