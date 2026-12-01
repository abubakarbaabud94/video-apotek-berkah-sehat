#!/usr/bin/env python3
"""Episode 12 - Obat sudah dibuka, tahan sampai kapan?"""
from eplib import *
VO = "vo/vo_batas.wav"; TOTAL = 48.4
BOUNDS = [6.4, 13.2, 22.1, 26.4, 30.6, 37.4, 42.85]
EVENTS = [('popx',2.84,.4),('thud',5.52,.55),('blip',6.78,.3),('tear',10.08,.4),('ding',17.06,.35),('buzz',18.6,.2),('ding',25.66,.35),
          ('blip',28.58,.35),('blip',29.86,.35),('click',32.1,.5),('click',32.7,.5),('buzz',34.0,.25),('thud',36.46,.55),('sparkle',40.24,.4),('jingle',43.1,.45)]

def s1(t, lt):
    vt = t - O
    im, d = bench(t); calendar_card(d, 8, 66); dropper(d, 52, 62, 2)
    big = view(im, shake=(4 if 5.52 < vt < 5.85 else 0), t=t)
    txt(big, vt, 0.0, "KEDALUWARSA", 330, 66)
    txt(big, vt, 1.08, "MASIH TAHUN DEPAN", 440, 52, YELLOW)
    txt(big, vt, 2.84, "TETES MATA LAMA", 1480, 54)
    txt(big, vt, 4.32, "MASIH AMAN?", 1580, 58, YELLOW)
    if vt > 5.52: stamp(big, 540, 650, "BELUM TENTU", 62, RED, -6, shake=(8 if vt < 5.9 else 0))
    return big

def s2(t, lt):
    vt = t - O
    im, d = bench(t)
    dropper(d, 10, 66, 2, cap=True)
    if vt > 10.08: dropper(d, 52, 66, 2, cap=False); R(d, 70, 58, 12, 10, hx('3066B5'))
    big = view(im)
    txt(big, vt, 6.78, "TANGGAL ED", 330, 66, YELLOW)
    txt(big, vt, 7.96, "BERLAKU SEBELUM DIBUKA", 440, 44)
    if vt > 8.72: chip(big, 276, 1420, "SEGEL UTUH", GREEN, vt, 8.72, 34)
    if vt > 10.08: chip(big, 804, 1420, "SUDAH DIBUKA", RED, vt, 10.08, 32)
    txt(big, vt, 11.04, "ADA BATAS PAKAI", 1540, 54)
    txt(big, vt, 12.5, "LEBIH PENDEK", 1630, 58, RED)
    return big

def s3(t, lt):
    vt = t - O
    im, d = scanlab(t); dropper(d, 20, 82, 1); tube(d, 42, 94)
    big = view(im)
    txt(big, vt, 13.6, "CONTOHNYA", 330, 66, YELLOW)
    txt(big, vt, 14.22, "TETES MATA BOTOL", 440, 50)
    txt(big, vt, 15.08, "& SALEP MATA", 530, 50)
    txt(big, vt, 15.96, "UMUMNYA PALING LAMA", 660, 42, GRN)
    if vt > 17.06: stamp(big, 540, 800, "28 HARI", 100, RED, -4, shake=(7 if vt < 17.45 else 0))
    txt(big, vt, 18.6, "TETES SEKALI PAKAI", 1430, 46)
    txt(big, vt, 19.84, "JAUH LEBIH SINGKAT", 1520, 48, ORG)
    txt(big, vt, 21.12, "CEK PETUNJUKNYA", 1610, 48, YELLOW)
    return big

def s4(t, lt):
    vt = t - O
    im, d = scanlab(t); sp(im, BOTTLE, 'abx', 33, 78, {'C': 'P'}, k=3)
    big = view(im)
    txt(big, vt, 22.44, "SIRUP ANTIBIOTIK", 330, 56, YELLOW)
    txt(big, vt, 23.36, "KERING + AIR", 440, 56)
    txt(big, vt, 24.58, "UMUMNYA HANYA", 640, 50, GRN)
    if vt > 25.66: stamp(big, 540, 820, "7 HARI", 112, RED, -4, shake=(7 if vt < 26.05 else 0))
    return big

def s5(t, lt):
    vt = t - O
    im, d = bench(t); sp(im, MEDBOX, 'mb', 8, 62, {'C': 'P'}, k=3); dropper(d, 56, 66, 2)
    big = view(im)
    txt(big, vt, 26.74, "TIAP PRODUK", 330, 62)
    txt(big, vt, 27.24, "BISA BERBEDA", 440, 60, YELLOW)
    ok(big, vt - 28.58, 1160, "CEK KEMASAN", "ikuti petunjuknya")
    ok(big, vt - 29.86, 1370, "TANYA APOTEKER", "kalau ragu")
    return big

def s6(t, lt):
    vt = t - O
    im, d = bench(t); dropper(d, 30, 62, 2, cap=False)
    if vt > 32.1:
        R(d, 31, 90, 27, 12, hx('f6f1e3')); d.rectangle([30, 89, 58, 102], outline=INK)
        for i in range(min(7, int((vt - 32.1) * 6))): R(d, 33 + i * 3, 94 + (i % 2) * 2, 2, 2, INK)
        sp(im, PEN, 'pen', 48, 100, None, k=2)
    big = view(im, shake=(4 if 36.46 < vt < 36.8 else 0), t=t)
    txt(big, vt, 30.96, "TIPS MUDAH", 330, 66, GRN)
    txt(big, vt, 32.1, "TULIS TANGGAL DIBUKA", 440, 46)
    no(big, vt - 34.0, 1300, "BERUBAH?", "warna, bau, atau bentuk")
    if vt > 36.46: stamp(big, 540, 1600, "JANGAN DIPAKAI", 56, RED, -5, shake=(8 if vt < 36.85 else 0))
    return big

def s7(t, lt):
    vt = t - O
    big = apotek_scene(t, vt, 40.24)
    txt(big, vt, 37.96, "PUNYA OBAT LAMA", 330, 56)
    txt(big, vt, 38.68, "DI RUMAH?", 430, 62, YELLOW)
    txt(big, vt, 39.52, "TANYAKAN DULU", 1450, 54)
    txt(big, vt, 40.24, "KE APOTEKER KAMI", 1550, 54, GRN)
    return big

def s8(t, lt): return cta(lt, t - O, 43.1, "KONSULTASI DULU,", "BARU PAKAI.")

frame = build([s1, s2, s3, s4, s5, s6, s7, s8], BOUNDS, TOTAL)

def cover(path):
    im, d = bench(1.0); calendar_card(d, 8, 66); dropper(d, 52, 62, 2)
    thumbnail(path, im, ["BELUM", "EXPIRED?"], ["BELUM TENTU", "AMAN"])

if __name__ == '__main__':
    main(frame, TOTAL, cover)
