---
name: sound
description: Add sound effects and music from style/sounds, then set the loudness for social platforms.
---
1. Read learnings.md and the Sound section of style/style.md.
2. Go through work/motion-plan.txt. Pick a sound from style/sounds only where the style rules call for one. Fewer is better: a sound on every movement gets tiring.
3. If there's music, keep it under the speech and lower it whenever someone talks.
4. Set the loudness once, at the end:
   ffmpeg -i work/edit.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:v copy work/edit_loud.mp4
5. List every sound you added and its time.
