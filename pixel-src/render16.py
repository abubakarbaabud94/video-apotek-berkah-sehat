#!/usr/bin/env python3
"""Episode 14 - Sebelum beli obat: Cek KLIK."""
from eplib import *
VO = "vo/vo_klik.wav"; TOTAL = 47.8
BOUNDS = [4.5, 10.35, 15.9, 24.6, 28.35, 32.85, 38.45, 42.65]
EVENTS = [('popx',1.52,.45),('thud',3.54,.55),('ding',4.96,.35),('blip',6.2,.35),('blip',7.26,.35),('blip',8.14,.35),
          ('ding',10.7,.35),('blip',12.4,.3),('blip',13.32,.3),('blip',14.16,.3),('blip',14.92,.3),('ding',16.44,.35),('popx',19.24,.35),('popx',20.82,.35),
          ('ding',25.14,.35),('buzz',26.88,.25),('buzz',28.64,.25),('buzz',30.22,.25),('thud',31.94,.6),('ding',33.52,.3),('sparkle',40.6,.4),('jingle',42.96,.45)]

def phone_shop(d, x, y, t):
    R(d, x, y, 36, 62, hx('2a2a38')); d.rectangle([x - 1, y - 1, x + 36, y + 62], outline=INK); R(d, x + 3, y + 5, 30, 50, hx('f6f1e3'))
    sp_y = y + 10
    R(d, x + 9, sp_y, 18, 16, hx('3066B5')); R(d, x + 16, sp_y + 3, 4, 10, hx('ffffff')); R(d, x + 13, sp_y + 6, 10, 4, hx('ffffff'))
    R(d, x + 7, y + 31, 22, 3, hx('8a8496')); R(d, x + 7, y + 37, 14, 3, RED)
    R(d, x + 6, y + 44, 24, 8, GREEN if int(t * 3) % 2 else hx('35a067'))

def s1(t, lt):
    vt = t - O
    im, d = bench(t); phone_shop(d, 27, 62, t)
    big = view(im, shake=(4 if 3.54 < vt < 3.9 else 0), t=t)
    txt(big, vt, 0.0, "OBAT MURAH ONLINE", 330, 52)
    txt(big, vt, 1.52, "MASUK KERANJANG?", 440, 54, YELLOW)
    if vt > 3.54: stamp(big, 540, 1640, "CEK KLIK DULU", 62, RED, -6, shake=(8 if vt < 3.95 else 0))
    return big

def s2(t, lt):
    vt = t - O
    im, d = scanlab(t)
    big = view(im)
    big_letter(big, vt, 4.96, "K", 400)
    txt(big, vt, 5.26, "KEMASAN", 600, 66)
    ok(big, vt - 6.2, 760, "UTUH", "pastikan sebelum beli")
    ok(big, vt - 7.26, 950, "TIDAK PENYOK", "dan tidak sobek")
    ok(big, vt - 8.94, 1140, "SEGEL ADA", "masih tersegel")
    return big

def s3(t, lt):
    vt = t - O
    im, d = scanlab(t)
    big = view(im)
    big_letter(big, vt, 10.7, "L", 400)
    txt(big, vt, 11.2, "LABEL", 600, 66)
    ok(big, vt - 12.06, 740, "NAMA OBAT", "baca dengan teliti")
    ok(big, vt - 13.32, 930, "KANDUNGAN", "zat aktifnya apa")
    ok(big, vt - 14.16, 1120, "ATURAN PAKAI", "berapa dan kapan")
    ok(big, vt - 14.92, 1310, "PERINGATAN", "jangan dilewatkan")
    return big

def s4(t, lt):
    vt = t - O
    im, d = scanlab(t)
    big = view(im)
    big_letter(big, vt, 16.44, "I", 400)
    txt(big, vt, 17.14, "IZIN EDAR", 600, 66)
    txt(big, vt, 18.28, "COCOKKAN NOMORNYA", 780, 48, YELLOW)
    chip(big, 540, 940, "APLIKASI BPOM MOBILE", hx('3066B5'), vt, 19.24, 34)
    chip(big, 540, 1070, "cekbpom.pom.go.id", GREEN, vt, 20.82, 36)
    txt(big, vt, 22.28, "NAMA & PRODUK", 1260, 54)
    txt(big, vt, 23.5, "HARUS SESUAI", 1360, 58, GRN)
    return big

def s5(t, lt):
    vt = t - O
    im, d = scanlab(t); calendar_card(d, 30, 82)
    big = view(im)
    big_letter(big, vt, 25.14, "K", 400)
    txt(big, vt, 25.78, "KEDALUWARSA", 600, 66)
    no(big, vt - 26.88, 1360, "LEWAT TANGGAL", "jangan dibeli")
    return big

def s6(t, lt):
    vt = t - O
    im, d = bench(t); sp(im, MEDBOX, 'mb', 27, 70, {'C': 'a'}, k=3)
    d.text((42, 54), "?", fill=YELLOW, font=font(F_TITLE, 14))
    big = view(im, shake=(5 if 31.94 < vt < 32.3 else 0), t=t)
    txt(big, vt, 28.64, "TIDAK TERDAFTAR?", 330, 54)
    txt(big, vt, 30.22, "DATANYA BEDA?", 440, 58, YELLOW)
    if vt > 31.94: stamp(big, 540, 1450, "JANGAN DIKONSUMSI", 48, RED, -6, shake=(8 if vt < 32.35 else 0))
    return big

def s7(t, lt):
    vt = t - O
    im, d = apotek_ext(t, day=True)
    person(im, RAKA, 20, 112, t, happy=True, seed=2); person(im, APT, 56, 112, t, talk=vt > 36.6, seed=7)
    big = view(im)
    ImageDraw.Draw(big).rectangle([0, 262, 1080, 520], fill=(16, 20, 32, 235))
    txt(big, vt, 33.22, "BELI OBAT", 330, 62)
    txt(big, vt, 34.22, "DI TEMPAT RESMI", 440, 56, YELLOW)
    txt(big, vt, 35.52, "JELAS ASALNYA", 1470, 54)
    txt(big, vt, 36.78, "ADA APOTEKER", 1580, 58, GRN)
    return big

def s8(t, lt):
    vt = t - O
    big = apotek_scene(t, vt, 40.6)
    txt(big, vt, 38.84, "MAU PASTIKAN", 330, 58)
    txt(big, vt, 39.44, "OBATMU AMAN?", 430, 58, YELLOW)
    txt(big, vt, 40.6, "MAMPIR KE", 1450, 56)
    txt(big, vt, 41.12, "APOTEK KAMI", 1550, 60, GRN)
    return big

def s9(t, lt): return cta(lt, t - O, 42.96, "CEK DULU,", "BARU BELI.")

frame = build([s1, s2, s3, s4, s5, s6, s7, s8, s9], BOUNDS, TOTAL)

def cover(path):
    im, d = bench(1.0); phone_shop(d, 27, 64, 0.5)
    thumbnail(path, im, ["BELI OBAT", "ONLINE?"], ["CEK KLIK", "DULU"])

if __name__ == '__main__':
    main(frame, TOTAL, cover)
