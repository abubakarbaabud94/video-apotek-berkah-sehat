#!/usr/bin/env bash
# Render batch EP08+: audio -> video (Intel QSV) -> mux -> thumbnail -> salin ke folder konten.
# Pemakaian: bash render_batch.sh 11 13 14      (angka = nomor renderNN.py)
export PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")" || exit 1
REPO="$(cd .. && pwd)"
DEST="C:/Users/abuba/OneDrive/Documents/00000 AMARTA BINTANG USADA/0000000 APOTEK & KLINIK BERKAH SEHAT KUDUS/KONTEN VIDEO/Seri Pixel Art"
TMP="$(mktemp -d)"
declare -A NAME=([10]=pixel-ep08-demam-musim-hujan [11]=pixel-ep09-takaran-obat-anak [13]=pixel-ep10-lupa-minum-obat
  [14]=pixel-ep11-batas-pakai-obat [15]=pixel-ep12-buang-obat [16]=pixel-ep13-cek-klik [17]=pixel-ep14-jamu-cespleng
  [18]=pixel-ep15-minum-obat-rebahan [19]=pixel-ep16-obat-saat-liburan)
fail=0
for n in "$@"; do
  name="${NAME[$n]}"; t0=$(date +%s)
  if { if [ -f "audio$n.py" ]; then python "audio$n.py"; else python mkmix.py "$n"; fi; } &&
     python "render$n.py" "$TMP/out$n.mp4" > "$TMP/render$n.log" &&
     ffmpeg -y -loglevel error -i "$TMP/out$n.mp4" -i "mix_v$n.wav" -map 0:v -map 1:a -af loudnorm=I=-14:TP=-1.0:LRA=9 -ar 48000 \
       -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$REPO/$name.mp4" &&
     python "render$n.py" cover "$REPO/$name-cover.jpg" &&
     cp "$REPO/$name.mp4" "$REPO/$name-cover.jpg" "$DEST/"; then
    echo "SELESAI $name $(( $(date +%s) - t0 )) dtk"
  else
    echo "GAGAL $name"; fail=1
  fi
  rm -f "mix_v$n.wav" "$TMP/out$n.mp4"
done
echo "BATCH BERAKHIR fail=$fail"
exit $fail
