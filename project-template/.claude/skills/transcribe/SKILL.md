---
name: transcribe
description: Transcribe the raw footage into work/transcript.json with a start and end time for every word.
---
1. Check each file in raw/ for a variable frame rate. If r_frame_rate and avg_frame_rate differ in ffprobe, convert it to a constant rate first and use the copy from then on:
   ffmpeg -i raw/NAME.mov -fps_mode cfr -r 30 -c:a copy work/NAME_cfr.mp4
2. Transcribe with word timestamps. Use WhisperX if it's installed, otherwise:
   whisper work/NAME.wav --model small --word_timestamps True --output_format json --output_dir work
3. Save the result as work/transcript.json. It must have a start and end for every word, not only for each sentence.
4. Fix the spelling of names the user mentioned in work/brief.md. Never change what was said and never move a timestamp.
5. Tell the user how long the transcript is and list any words you weren't sure about.
