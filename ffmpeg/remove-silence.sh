#!/bin/sh
# Usage: ./remove-silence.sh talk.mp4 out.mp4
in="$1"; out="$2"; pad=0.15
gaps=$(ffmpeg -hide_banner -i "$in" -af silencedetect=noise=-30dB:d=0.5 -f null - 2>&1 |
  awk -v p="$pad" '/silence_start/ {s = $NF + p}
    /silence_end/ {e = $5 - p; if (e > s) {printf "%sbetween(t,%.3f,%.3f)", sep, s, e; sep = "+"}}')
[ -z "$gaps" ] && { echo "No silence found. Try a higher noise level, such as -25dB."; exit 1; }
ffmpeg -hide_banner -i "$in" \
  -vf "select='not($gaps)',setpts=N/FRAME_RATE/TB" \
  -af "aselect='not($gaps)',asetpts=N/SR/TB" "$out"
