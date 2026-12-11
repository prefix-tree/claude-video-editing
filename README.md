# Edit video with Claude Code: skills, style file and ffmpeg commands

Ready-to-copy files for editing video with Claude Code: a one-skill quick start that turns a talking clip into a captioned Reel, a project template with one skill per stage of the edit, a style file, and the ffmpeg commands behind it all.

Each file comes from a [Cutleap guide](https://cutleap.com/guides), and the guides explain why each step is done the way it is.

## What's here

| Folder | What it is | Guide |
| --- | --- | --- |
| [quick-start](quick-start) | One skill, `/cut-reel`, and a script that cuts pauses. Turns `talk.mp4` into a 1080x1920 video with burned-in captions. | [Quick start](https://cutleap.com/guides/edit-video-with-claude#quick-start-a-captioned-reel-with-ffmpeg-and-whisper) |
| [project-template](project-template) | A folder layout with one skill per stage (brief, transcribe, cut, plan motion, build motion, sound, finish), a master `/edit-video` skill, a style file and a learnings file. | [The full setup](https://cutleap.com/guides/edit-video-with-claude#the-full-setup) |
| [skills](skills) | Three standalone skills: `trim-pauses`, a `talking-head-shorts` style skill, and `edit-reel` for UberScene. | [Claude skills for video editing](https://cutleap.com/guides/claude-skills-video-editing) |
| [ffmpeg](ffmpeg) | Remove silence, mute, fix sync drift, burn captions, set loudness. | [ffmpeg remove silence](https://cutleap.com/guides/ffmpeg-remove-silence) |

## Quick start (about 45 minutes, mostly downloads)

On a Mac with Homebrew:

```
curl -fsSL https://claude.ai/install.sh | bash
brew install ffmpeg ffmpeg-full whisper-cpp
mkdir -p ~/.cache/whisper-cpp
curl -L -o ~/.cache/whisper-cpp/ggml-small.en.bin \
  https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-small.en.bin
```

Then copy the `quick-start` folder, put your clip in it as `talk.mp4`, and run Claude Code there:

```
cp -R quick-start my-reel && cd my-reel
cp ~/Movies/talk.mp4 .
claude
```

Type `/cut-reel talk.mp4` and name anything Whisper might misspell, such as your own name. You get `talk_cut.mp4` without the pauses, `talk_cut.srt` with the captions, and `talk_reel.mp4`, the finished vertical video.

If something breaks, the guide has a [troubleshooting list](https://cutleap.com/guides/edit-video-with-claude#when-the-quick-start-goes-wrong).

## The full setup

Copy `project-template` as your editing folder. Put each video's footage in `videos/<date>-<name>/raw/`, then run `/edit-video` in Claude Code. It runs the stages in order and stops for you to review after the cut, after the motion plan and after the graphics.

Before the first video, replace `style/style.md` with your own rules: put five to ten clips you like in `style/references/` and ask Claude to describe their pacing, captions, motion and sound. Then delete the example notes in `learnings.md`. Claude adds to it after each round of feedback, which is why later videos need fewer changes.

The skills are plain text. Read them, and change anything that doesn't fit how you edit.

## What has been tested

- `quick-start/cut_silences.py` and `ffmpeg/remove-silence.sh` were run on test clips with ffmpeg 9.0.2.
- The quick-start skill follows each tool's documentation.
- The stage skills in `project-template` and the UberScene skill are starting points written from the guides. They haven't been run end to end, so expect to adjust them.

Found a problem or have a better version of a skill? Open an issue or a pull request.

## About

Made by the team behind [Cutleap](https://cutleap.com), a video editor you talk to, in early access. We also make [UberScene](https://github.com/prefix-tree/uberscene), the open-source engine the `edit-reel` skill uses.

MIT licensed.
