#!/usr/bin/env python3
"""Episode 8 - Demam di musim hujan: jangan asal pilih obat."""
from eplib import *
TOTAL = 53.6

def rain_room(t, vt):
    im, d = bedroom(t); raindrops(d, t, 8, 12, 32, 38, 22)
    person(im, RAKA, 56, 112, t, talk=False, sick=True, seed=1)
    thermometer(d, 76, 66, min(1, .35 + vt * .22), 34)
    return im, d

def s1(t, lt):
    vt = t - O
    im, d = rain_room(t, vt); raindrops(d, t, 0, 0, W, H, 26)
    big = view(im)
    txt(big, vt, 0.0, "MUSIM HUJAN", 330, 66)
    txt(big, vt, 1.42, "DEMAM TINGGI?", 440, 66, RED)
    txt(big, vt, 2.46, "LANGSUNG MINUM", 1500, 48)
    txt(big, vt, 3.0, "OBAT APA SAJA?", 1590, 48, YELLOW)
    return big

def s2(t, lt):
    vt = t - O
    im, d = scanlab(t)
    if vt > 8.46: mosquito(d, 40 + int(math.sin(t * 3) * 6), 80 + int(math.cos(t * 4) * 5), t, 1.7)
    else: thermometer(d, 42, 56, .8, 44)
    big = view(im, shake=(4 if 9.22 < vt < 9.55 else 0), t=t)
    txt(big, vt, 4.78, "TUNGGU DULU!", 330, 66, YELLOW)
    txt(big, vt, 6.0, "DEMAM PUNYA", 1330, 54)
    txt(big, vt, 7.12, "BANYAK PENYEBAB", 1420, 54)
    txt(big, vt, 9.22, "DEMAM BERDARAH", 1590, 62, RED)
    return big

def s3(t, lt):
    vt = t - O
    im, d = scanlab(t); mosquito(d, 40 + int(math.sin(t * 3) * 4), 56, t, 1.0)
    big = view(im)
    txt(big, vt, 10.64, "DICURIGAI", 330, 62)
    txt(big, vt, 11.48, "DEMAM BERDARAH?", 440, 58, YELLOW)
    mark_row(big, vt - 13.08, 880, "ASPIRIN", "hindari", RED, 'x')
    mark_row(big, vt - 13.72, 1070, "IBUPROFEN", "hindari", RED, 'x')
    if vt > 15.54: stamp(big, 540, 1440, "RISIKO PERDARAHAN", 46, RED, -5, shake=(8 if vt < 15.95 else 0))
    return big

def s4(t, lt):
    vt = t - O
    im, d = bench(t); glass(d, 70, 128, hx('7fc4ff'), 2); sp(im, MEDBOX, 'mb', 10, 108, {'C': 'P'}, k=2)
    big = view(im)
    txt(big, vt, 17.52, "TURUNKAN DEMAM", 330, 60, YELLOW)
    check_row(big, vt - 19.22, 560, "PARASETAMOL", "sesuai petunjuk kemasan", GREEN)
    check_row(big, vt - 22.36, 750, "CUKUPI MINUM", "jangan sampai kurang cairan", GREEN)
    check_row(big, vt - 23.56, 940, "PERIKSAKAN DIRI", "ke dokter atau puskesmas", GREEN)
    return big

def s5(t, lt):
    vt = t - O
    im, d = scanlab(t)
    pulse = .5 + .5 * math.sin(vt * 8)
    im = light(im, (.85, .85, .85), [(45, 50, 70, .4 * pulse, (1.0, .1, .1))])
    big = view(im)
    txt(big, vt, 25.26, "WASPADA", 330, 70, RED)
    txt(big, vt, 25.78, "TANDA BAHAYA", 445, 62)
    mark_row(big, vt - 27.08, 560, "NYERI PERUT HEBAT", "segera periksa", RED, 'x')
    mark_row(big, vt - 28.08, 750, "MUNTAH TERUS", "tidak berhenti", RED, 'x')
    mark_row(big, vt - 30.04, 940, "PERDARAHAN", "dari gusi atau hidung", RED, 'x')
    mark_row(big, vt - 31.88, 1130, "ADA DARAH", "pada muntah atau BAB", RED, 'x')
    mark_row(big, vt - 34.16, 1320, "LEMAS / GELISAH", "badan terasa sangat lemas", RED, 'x')
    return big

def s6(t, lt):
    vt = t - O
    im, d = bench(t)
    lvl = .9 - .6 * ease((vt - 38.24) / 1.2) if vt > 38.24 else .9
    thermometer(d, 20, 52, lvl, 48)
    person(im, RAKA, 56, 118, t, sick=vt < 39.68, happy=vt >= 39.68 and vt < 40.4, seed=2)
    big = view(im, shake=(5 if 41.3 < vt < 41.65 else 0), t=t)
    txt(big, vt, 36.66, "SERING MUNCUL", 330, 54)
    txt(big, vt, 37.8, "SAAT DEMAM TURUN", 430, 54, YELLOW)
    if vt > 39.68: stamp(big, 540, 580, "BELUM TENTU SEMBUH", 44, RED, -5, shake=(6 if vt < 40.0 else 0))
    txt(big, vt, 41.3, "SEGERA KE", 1540, 54)
    txt(big, vt, 41.66, "RUMAH SAKIT", 1630, 62, GRN)
    return big

def s7(t, lt):
    vt = t - O
    big = apotek_scene(t, vt, 45.02)
    txt(big, vt, 43.18, "BINGUNG PILIH", 330, 54)
    txt(big, vt, 43.94, "OBAT DEMAM?", 430, 60, YELLOW)
    txt(big, vt, 45.02, "TANYA", 1440, 56)
    txt(big, vt, 45.24, "APOTEKER KAMI", 1540, 58, GRN)
    return big

def s8(t, lt):
    return cta(lt, t - O, 48.3)

frame = build([s1, s2, s3, s4, s5, s6, s7, s8], [4.45, 10.25, 17.15, 24.7, 36.2, 42.6, 47.85], TOTAL)

def cover(path):
    im, d = bedroom(2.0); raindrops(d, 2.0, 0, 0, W, H, 45)
    person(im, RAKA, 20, 106, 2.0, sick=True, bob=False); mosquito(d, 62, 74, 2.0, 1.4)
    thermometer(d, 42, 66, .92, 30)
    thumbnail(path, im, ["DEMAM", "MUSIM HUJAN?"], ["JANGAN", "ASAL OBAT"])

if __name__ == '__main__':
    main(frame, TOTAL, cover)
