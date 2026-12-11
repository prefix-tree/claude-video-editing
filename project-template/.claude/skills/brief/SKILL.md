---
name: brief
description: Start a video edit by asking what the video is for and confirming the raw files.
---
1. Ask the user: what the video is about, who it's for, roughly how long it should be, where it will be posted, and whether they want anything special.
2. List every file in raw/ with its length, resolution and frame rate (use ffprobe). Ask the user to confirm these are the right files.
3. Write the answers to work/brief.md. Every later stage reads it.
