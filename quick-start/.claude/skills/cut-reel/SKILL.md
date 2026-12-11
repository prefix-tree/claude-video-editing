---
name: cut-reel
description: Cut pauses from a talking-head video, transcribe it and burn in captions for Reels, TikTok and Shorts.
disable-model-invocation: true
---
Work on the video file the user names. Never overwrite the original.

1. Cut pauses: python3 cut_silences.py NAME.mp4 NAME_cut.mp4
   Tell the user how many seconds were cut.
2. Make audio for Whisper:
   ffmpeg -y -i NAME_cut.mp4 -ar 16000 -ac 1 -c:a pcm_s16le NAME_cut.wav
3. Transcribe into short caption lines:
   whisper-cli -m ~/.cache/whisper-cpp/ggml-small.en.bin -f NAME_cut.wav -osrt -of NAME_cut -ml 24 -sow
4. Read NAME_cut.srt. Fix misspelled names the user has told you about.
   Never change what was said, and never move the timestamps.
5. Export a 1080x1920 video with burned-in captions:
   "$(brew --prefix ffmpeg-full)/bin/ffmpeg" -y -i NAME_cut.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,subtitles=NAME_cut.srt:force_style='FontName=Arial,Bold=1,FontSize=13,Outline=2,Alignment=2,MarginV=70'" -c:a copy NAME_reel.mp4
6. Say where the file is, and list anything you weren't sure about.
