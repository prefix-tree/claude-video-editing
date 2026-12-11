---
name: edit-video
description: Edit one video from videos/<name>/raw into videos/<name>/final, stage by stage, stopping for review after the cut and after the motion graphics.
disable-model-invocation: true
---
Work in the video folder the user names. Never change anything in raw/. Write only to work/ and final/.

Run these skills in order:

1. brief
2. transcribe
3. cut. Stop and ask the user to review work/preview-cut.mp4.
4. plan-motion. Stop and ask the user to review work/motion-plan.txt.
5. build-motion. Stop and ask the user to review work/preview-motion.mp4.
6. sound
7. finish

Before each stage, write the stage name and the time to work/progress.txt, so a new chat can pick up where this one stopped. If work/progress.txt already exists, carry on from the last stage it names.

Skip any stage the brief says this video doesn't need, and say which ones you skipped.

After each round of feedback, add what you learned to learnings.md under Cuts, Motion, Sound or Captions, with the date. One line per note.
