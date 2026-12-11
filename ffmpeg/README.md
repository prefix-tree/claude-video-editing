# ffmpeg commands for editing talking videos

Every command here comes from a Cutleap guide. The guide links explain why each one works the way it does.

## Remove silence from a video

```
./remove-silence.sh talk.mp4 out.mp4
```

[remove-silence.sh](remove-silence.sh) cuts every pause quieter than -30 dB that lasts half a second or more, from the picture and the sound together, and leaves 0.15 seconds of air on each side. Don't use the silenceremove filter on video: it only shortens the sound, so everything after the first pause goes out of sync.

If it finds no silence, the room is louder than -30 dB. Try -25dB. If it cuts soft words, try -35dB.

For long recordings with hundreds of pauses, use [cut_silences.py](../quick-start/cut_silences.py) instead. It cuts with trim and concat, which scales better.

Guide: [How to remove silence from a video with ffmpeg](https://cutleap.com/guides/ffmpeg-remove-silence)

## Find the quiet parts only

```
ffmpeg -i talk.mp4 -af silencedetect=noise=-30dB:d=0.5 -f null -
```

## Mute a whole video, or one section

```
ffmpeg -i talk.mp4 -c:v copy -an silent.mp4
ffmpeg -i talk.mp4 -c:v copy -af "volume=enable='between(t,5,10)':volume=0" muted.mp4
```

To mute several parts, join them with a plus sign: `between(t,5,10)+between(t,42,45)`.

## Fix phone video that drifts out of sync

Phones record at a variable frame rate. Convert to a steady one before you cut or transcribe:

```
ffmpeg -i phone.mov -fps_mode cfr -r 30 -c:a copy steady.mp4
```

Guide: [Why phone video drifts out of sync](https://cutleap.com/guides/phone-video-sync-drift)

## Make audio for Whisper

```
ffmpeg -y -i talk.mp4 -ar 16000 -ac 1 -c:a pcm_s16le talk.wav
```

## Burn captions into a vertical 1080x1920 video

Needs ffmpeg built with libass. On a Mac, `brew install ffmpeg-full`; plain Homebrew ffmpeg has no subtitles filter.

```
"$(brew --prefix ffmpeg-full)/bin/ffmpeg" -y -i talk.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,subtitles=talk.srt:force_style='FontName=Arial,Bold=1,FontSize=13,Outline=2,Alignment=2,MarginV=70'" -c:a copy talk_reel.mp4
```

Guide: [How word-by-word captions work](https://cutleap.com/guides/how-word-by-word-captions-work)

## Set the loudness for social platforms

```
ffmpeg -i edit.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:v copy final.mp4
```
