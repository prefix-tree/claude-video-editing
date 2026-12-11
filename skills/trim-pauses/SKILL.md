---
name: trim-pauses
description: Remove pauses longer than 0.6 seconds from a talking video with ffmpeg. Use when asked to cut pauses, dead air or silences.
---

1. Run ffmpeg silencedetect on the input at -30dB with d=0.6 and save the output to work/silences.txt.
2. Turn the silences into a list of ranges to keep. Leave 0.1 s of padding on each side so words aren't clipped.
3. Show me how many cuts you plan and the new length before rendering anything.
4. Render work/trimmed.mp4. Cut audio and video together so they stay in sync.
5. Never estimate a timestamp. Every number must come from silences.txt.
