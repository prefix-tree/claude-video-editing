"""Cut long pauses from a video. Usage: python3 cut_silences.py in.mp4 out.mp4"""
import re, subprocess, sys

src, out = sys.argv[1], sys.argv[2]
MIN_GAP, KEEP = 0.5, 0.15  # cut pauses longer than 0.5s, leave 0.15s of air on each side

log = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", f"silencedetect=noise=-30dB:d={MIN_GAP}", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
duration = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                                capture_output=True, text=True).stdout)
starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]

keep, pos = [], 0.0
for s, e in zip(starts, ends):
    if s + KEEP > pos:
        keep.append((pos, s + KEEP))
    pos = max(pos, e - KEEP)
keep.append((pos, duration))

# Re-encode instead of stream-copying, so cuts land on the exact frame and the audio doesn't click.
parts = "".join(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[a{i}];"
                for i, (a, b) in enumerate(keep))
joins = "".join(f"[v{i}][a{i}]" for i in range(len(keep)))
graph = f"{parts}{joins}concat=n={len(keep)}:v=1:a=1[v][a]"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-filter_complex", graph, "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-crf", "18", "-c:a", "aac", out], check=True)
print(f"kept {len(keep)} parts, {sum(b - a for a, b in keep):.1f}s of {duration:.1f}s")
