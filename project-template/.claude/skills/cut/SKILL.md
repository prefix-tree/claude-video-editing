---
name: cut
description: Remove pauses, stumbles and retakes from a talking video and write an edit decision list.
---

1. Read learnings.md and apply anything under "Cuts".
2. Read work/transcript.json. Never estimate a timestamp; every number comes from the transcript.
3. Find pauses longer than the limit in style/style.md, filler words, and sentences
   said more than once. Keep the last complete take of each.
4. If raw/ contains a script, follow its order.
5. Write work/edl.tsv with one row per kept range: start, end, label.
   Start and end on word boundaries, with 0.05 s of padding.
6. Render a quick preview to work/preview-cut.mp4 and tell me the old and new length.
