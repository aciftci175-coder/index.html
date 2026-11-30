#!/usr/bin/env python3
"""clip_short.py - cut real Shorts out of a long video file (local ffmpeg).

    python3 studio/clip_short.py studio/jobs/<id> /path/to/video.mp4
    python3 studio/clip_short.py studio/jobs/<id> /path/to/video.mp4 --only short2

Reads  <job>/shorts/clips.json
Writes <job>/shorts/out/<id>.mp4   1080x1920, 30 fps, original audio

clips.json:
{ "layout": "blur",                 # "blur" = whole 16:9 frame in the middle on a blurred copy (default,
                                    #   best for gameplay); "crop" = centre crop to 9:16
  "clips": [
    { "id": "short1", "start": "19:05", "end": "19:45",       # mm:ss or h:mm:ss or seconds
      "hook": "Saldıran köpeği mamayla durdurabilir miyiz?",  # shown the first 2.5 s, optional
      "crop_x": 0.5 } ] }                                     # crop layout only: 0..1 horizontal focus

The video file must be yours to use. This tool cuts and reframes; it does not download anything.
"""
import json, os, subprocess, sys, tempfile, textwrap

W, H, FPS = 1080, 1920, 30
FONT = next((f for f in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                         "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"] if os.path.exists(f)), None)

def secs(t):
    if isinstance(t, (int, float)): return float(t)
    p = [float(x) for x in str(t).split(":")]
    return sum(v * 60 ** i for i, v in enumerate(reversed(p)))

def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: sys.exit("ffmpeg failed:\n" + r.stderr[-1500:])

def cut(video, c, layout, outdir):
    a, b = secs(c["start"]), secs(c["end"])
    if b - a > 60: print(f"  warning: {c['id']} is {b-a:.0f}s, over the 60s Shorts limit")
    fx = float(c.get("crop_x", 0.5))
    if layout == "crop":
        vf = f"[0:v]scale=-2:{H},crop={W}:{H}:(iw-{W})*{fx}:0,setsar=1,fps={FPS}[v0]"
    else:
        vf = (f"[0:v]split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
              f"boxblur=30:5,eq=brightness=-0.2[bg];[b]scale={W}:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,"
              f"setsar=1,fps={FPS}[v0]")
    tmp = None
    if c.get("hook") and FONT:
        tmp = tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8")
        tmp.write("\n".join(textwrap.wrap(c["hook"], 20))); tmp.close()
        vf += (f";[v0]drawtext=fontfile={FONT}:textfile={tmp.name}:fontsize=76:fontcolor=white:"
               f"x=(w-text_w)/2:y=h*0.10:line_spacing=12:borderw=4:bordercolor=black@0.8:"
               f"box=1:boxcolor=black@0.35:boxborderw=22:enable='lt(t,2.5)'[v]")
    else:
        vf += ";[v0]null[v]"
    out = os.path.join(outdir, f"{c['id']}.mp4")
    sh(["ffmpeg", "-y", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", video,
        "-filter_complex", vf, "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "veryfast",
        "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out])
    if tmp: os.unlink(tmp.name)
    return out, b - a

def main():
    a = sys.argv[1:]
    if len(a) < 2: print(__doc__); sys.exit(1)
    job, video = a[0], a[1]
    if not os.path.exists(video): sys.exit(f"video not found: {video}")
    path = os.path.join(job, "shorts", "clips.json")
    if not os.path.exists(path): sys.exit(f"missing {path}")
    spec = json.load(open(path, encoding="utf-8"))
    outdir = os.path.join(job, "shorts", "out"); os.makedirs(outdir, exist_ok=True)
    clips = spec["clips"]
    if "--only" in a: clips = [c for c in clips if c["id"] == a[a.index("--only") + 1]]
    for c in clips:
        out, d = cut(video, c, spec.get("layout", "blur"), outdir)
        print(f"{out}  {d:.1f}s")

if __name__ == "__main__":
    main()
