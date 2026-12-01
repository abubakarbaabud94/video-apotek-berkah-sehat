#!/usr/bin/env python3
"""Episode 11 - Lupa minum obat, harus bagaimana? (EP10 tidak diproduksi: topiknya sama dengan EP06)."""
from eplib import *
TOTAL = 48.9

def s1(t, lt):
    vt = t - O
    im, d = bench(t); clock(d, 24, 66, vt, 0.0)
    person(im, RAKA, 56, 112, t, talk=vt < 4.0, sick=True, seed=1)
    if vt > 2.36:
        pill(d, 20, 108, hx('f4f4f4'), 2); pill(d, 38, 108, hx('f4f4f4'), 2)
    big = view(im, shake=(5 if 4.2 < vt < 4.6 else (2 if vt < .6 else 0)), t=t)
    txt(big, vt, 0.0, "WADUH!", 330, 80, RED)
    txt(big, vt, 0.74, "JAM OBAT LEWAT", 450, 56)
    txt(big, vt, 2.36, "MINUM 2 SEKALIGUS?", 1470, 48, YELLOW)
    if vt > 4.2: stamp(big, 540, 1630, "JANGAN!", 80, RED, -7, shake=(8 if vt < 4.65 else 0))
    return big

def s2(t, lt):
    vt = t - O
    im, d = bench(t)
    pill(d, 28, 66, hx('f4f4f4'), 3); pill(d, 62, 66, hx('f4f4f4'), 3)
    if vt > 6.54:
        d.line([(14, 52), (76, 80)], fill=RED, width=3); d.line([(76, 52), (14, 80)], fill=RED, width=3)
    big = view(im)
    txt(big, vt, 5.38, "ATURAN PERTAMA", 330, 58, YELLOW)
    mark_row(big, vt - 6.54, 1100, "GANDAKAN DOSIS", "untuk ganti yang terlupa", RED, 'x')
    mark_row(big, vt - 9.4, 1300, "KECUALI", "disuruh dokter", ORG, '?')
    return big

def s3(t, lt):
    vt = t - O
    im, d = bench(t)
    rise = int((1 - ease((vt - 11.18) / .5)) * 70)
    sp(im, MEDBOX, 'mb', 4, 96, {'C': 'P'}, k=2); paper_sheet(d, 34, 52 + rise, 44, 56, 8)
    if vt > 13.82: d.rectangle([36, 72, 76, 86], outline=RED, width=2)
    big = view(im)
    txt(big, vt, 11.18, "CEK BROSUR", 330, 66, YELLOW)
    txt(big, vt, 12.22, "DI DALAM KEMASAN", 440, 52)
    txt(big, vt, 13.82, "ADA PETUNJUK", 1480, 54)
    txt(big, vt, 14.84, "DOSIS TERLEWAT", 1580, 54, GRN)
    return big

def s4(t, lt):
    vt = t - O
    im, d = scanlab(t)
    big = view(im)
    txt(big, vt, 16.26, "ATURANNYA", 330, 66)
    txt(big, vt, 16.82, "BISA BERBEDA", 440, 62, YELLOW)
    mark_row(big, vt - 17.96, 660, "JENIS OBAT", "tiap obat punya aturan", ORG, '?')
    mark_row(big, vt - 19.4, 870, "BERAPA KALI", "diminum dalam sehari", ORG, '?')
    mark_row(big, vt - 21.4, 1080, "TERLAMBAT", "sudah berapa lama", ORG, '?')
    return big

def s5(t, lt):
    vt = t - O
    im, d = scanlab(t)
    big = view(im)
    txt(big, vt, 23.22, "OBAT TERTENTU", 330, 58)
    txt(big, vt, 24.06, "BUTUH SARAN KHUSUS", 440, 50, RED)
    mark_row(big, vt - 25.72, 560, "INSULIN", "tanyakan dulu", ORG, '?')
    mark_row(big, vt - 26.68, 750, "PENGENCER DARAH", "tanyakan dulu", ORG, '?')
    mark_row(big, vt - 27.82, 940, "OBAT KEJANG", "tanyakan dulu", ORG, '?')
    mark_row(big, vt - 29.1, 1130, "PIL KB", "tanyakan dulu", ORG, '?')
    txt(big, vt, 30.24, "JANGAN MENEBAK", 1430, 56)
    txt(big, vt, 31.26, "LANGSUNG TANYA", 1530, 56, GRN)
    return big

def s6(t, lt):
    vt = t - O
    im, d = bench(t)
    if vt > 33.98: phone_alarm(d, 33, 94, t)
    if vt > 35.38: pillbox_week(d, 7, 140)
    big = view(im)
    txt(big, vt, 32.54, "BIAR TIDAK LUPA", 330, 58, YELLOW)
    check_row(big, vt - 33.98, 500, "ALARM DI HP", "setel sesuai jam obat", GREEN)
    check_row(big, vt - 35.38, 690, "KOTAK OBAT", "yang dibagi per hari", GREEN)
    check_row(big, vt - 36.8, 880, "KEBIASAAN RUTIN", "minum bersamaan", GREEN)
    return big

def s7(t, lt):
    vt = t - O
    big = apotek_scene(t, vt, 41.14)
    txt(big, vt, 39.52, "TERLANJUR LUPA", 330, 56)
    txt(big, vt, 40.3, "DAN BINGUNG?", 430, 56, YELLOW)
    txt(big, vt, 41.14, "HUBUNGI", 1450, 56)
    txt(big, vt, 41.5, "APOTEKER KAMI", 1550, 58, GRN)
    return big

def s8(t, lt):
    return cta(lt, t - O, 43.96)

frame = build([s1, s2, s3, s4, s5, s6, s7, s8], [4.85, 10.7, 15.8, 22.7, 32.05, 39.05, 43.5], TOTAL)

def cover(path):
    im, d = bench(1.0); clock(d, 24, 70, 1.3, 0.0)
    person(im, RAKA, 56, 108, 1.0, sick=True, bob=False)
    pill(d, 18, 104, hx('f4f4f4'), 2); pill(d, 38, 104, hx('f4f4f4'), 2)
    thumbnail(path, im, ["LUPA", "MINUM OBAT?"], ["JANGAN", "DIDOBEL"])

if __name__ == '__main__':
    main(frame, TOTAL, cover)
