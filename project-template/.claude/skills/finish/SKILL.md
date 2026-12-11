---
name: finish
description: Add word-by-word captions, check the video for errors and export it to final/.
---
1. Make captions from work/transcript.json, timed to the final cut. Two to four words at a time unless style/style.md says otherwise.
2. Keep captions clear of the bottom fifth of the frame and the right edge, where TikTok, Reels and Shorts put their buttons.
3. Check your own work before the user sees it:
   - export a still just before and after every cut, and look for half-blinks and clipped words
   - compare the audio and video lengths
   - look for black frames (ffmpeg blackdetect)
   - decode the whole file once to make sure it isn't corrupt: ffmpeg -v error -i FILE -f null -
4. Fix what you find, then export to final/ and tell the user what you fixed.
5. Ask the user to watch it once with sound and once without.
