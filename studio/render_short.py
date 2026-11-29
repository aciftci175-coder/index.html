#!/usr/bin/env python3
"""render_short.py - the last stage of the studio: shorts.json -> vertical MP4 files (local, ffmpeg).

    python3 studio/render_short.py studio/jobs/<id>            # every Short in shorts/shorts.json
    python3 studio/render_short.py studio/jobs/<id> --only 2   # just the second one
    python3 studio/render_short.py --demo                      # smoke test, no job needed

Reads  <job>/shorts/shorts.json   (written by the /yt-render skill from the brief's Shorts)
Writes <job>/shorts/out/<id>.mp4  1080x1920, 30 fps, burned-in text, AAC audio track

What it makes: text-driven Shorts. Each scene is a card (big on-screen line, optional small caption,
optional background image/video you supply). If you give a voiceover file, the scene durations are
stretched to fit it; if not, the file is silent and durations come from the text (~2.8 words/sec),
so you can drop your own voice over it in any editor. It does NOT generate faces, footage or speech,
and it publishes nothing.

shorts.json shape:
{
  "source": "Kanal - Video adi (https://youtu.be/...)",       # shown as a small credit on the last card
  "shorts": [
    { "id": "short1",
      "voiceover": "path/to/voice.wav",                         # optional
      "music": "path/to/loop.mp3",                              # optional, mixed at low volume
      "theme": {"bg": "#101820", "fg": "#FFFFFF", "accent": "#FFD23F"},   # optional
      "scenes": [
        {"text": "Ana satir", "caption": "kucuk alt yazi", "dur": 3.0,    # dur optional
         "bg": "clip.mp4", "bg_start": 12.0}                              # bg/bg_start optional
      ] } ]
}
"""
import json, os, re, subprocess, sys, tempfile, textwrap

W, H, FPS = 1080, 1920, 30
WPS = 2.8                      # spoken words per second, for silent timing
FONTS = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
         "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf",
         "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf"]
DEFAULT_THEME = {"bg": "#101820", "fg": "#FFFFFF", "accent": "#FFD23F"}

def font():
    for f in FONTS:
        if os.path.exists(f): return f
    sys.exit("no usable bold font found; edit FONTS in render_short.py")

def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: sys.exit("ffmpeg failed:\n" + r.stderr[-1500:])
    return r.stdout

def probe_dur(path):
    out = sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path])
    return float(out.strip())

def ff_color(c): return "0x" + c.lstrip("#")

def wrap(text, width):
    return "\n".join(textwrap.wrap(text, width=width, break_long_words=False)) or " "

def scene_dur(s):
    if s.get("dur"): return float(s["dur"])
    n = len(re.findall(r"\w+", s.get("text", "") + " " + s.get("caption", "")))
    return max(1.8, n / WPS + 0.6)

def render_scene(s, theme, ft, tmp, idx, dur, credit=None):
    seg = os.path.join(tmp, f"s{idx}.mp4")
    inputs, chain = [], []
    bg = s.get("bg")
    if bg and os.path.exists(bg):
        if re.search(r"\.(png|jpe?g|webp)$", bg, re.I):
            inputs = ["-loop", "1", "-t", f"{dur}", "-i", bg]
        else:
            inputs = ["-ss", str(s.get("bg_start", 0)), "-t", f"{dur}", "-stream_loop", "-1", "-i", bg]
        chain.append(f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                     f"setsar=1,fps={FPS},eq=brightness=-0.18[b]")
    else:
        inputs = ["-f", "lavfi", "-t", f"{dur}", "-i", f"color=c={ff_color(theme['bg'])}:s={W}x{H}:r={FPS}"]
        chain.append("[0:v]null[b]")
    files, last = [], "b"
    def add_text(name, text, size, color, ypos, width, box=False):
        p = os.path.join(tmp, f"s{idx}_{name}.txt")
        open(p, "w", encoding="utf-8").write(wrap(text, width))
        nonlocal last
        nxt = f"v{name}"
        extra = ":box=1:boxcolor=black@0.45:boxborderw=24" if box else ""
        chain.append(f"[{last}]drawtext=fontfile={ft}:textfile={p}:fontsize={size}:fontcolor={ff_color(color)}:"
                     f"x=(w-text_w)/2:y={ypos}:line_spacing=14:borderw=3:bordercolor=black@0.7{extra}[{nxt}]")
        last = nxt
    if s.get("text"):
        n = len(s["text"])
        size = 96 if n < 40 else 80 if n < 90 else 64
        width = 16 if size == 96 else 20 if size == 80 else 26
        add_text("t", s["text"], size, theme["fg"], "(h-text_h)/2-120", width)
    if s.get("caption"):
        add_text("c", s["caption"], 48, theme["accent"], "h*0.70", 34, box=True)
    if credit:
        add_text("k", credit, 30, theme["fg"], "h-170", 60)
    chain.append(f"[{last}]fade=t=in:d=0.15,fade=t=out:st={max(dur-0.15,0)}:d=0.15,format=yuv420p[o]")
    sh(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(chain), "-map", "[o]",
        "-r", str(FPS), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", seg])
    return seg

def render_short(sh_spec, source, outdir):
    theme = {**DEFAULT_THEME, **sh_spec.get("theme", {})}
    ft = font()
    scenes = sh_spec["scenes"]
    durs = [scene_dur(s) for s in scenes]
    vo = sh_spec.get("voiceover")
    if vo and os.path.exists(vo):
        target = probe_dur(vo) + 0.4
        k = target / sum(durs); durs = [d * k for d in durs]
    total = sum(durs)
    if total > 60: print(f"  warning: {sh_spec['id']} runs {total:.0f}s, over the 60s Shorts limit")
    with tempfile.TemporaryDirectory() as tmp:
        segs = []
        for i, (s, d) in enumerate(zip(scenes, durs)):
            credit = f"Kaynak: {source}" if (source and i == len(scenes) - 1) else None
            segs.append(render_scene(s, theme, ft, tmp, i, d, credit))
        lst = os.path.join(tmp, "list.txt")
        open(lst, "w").write("".join(f"file '{p}'\n" for p in segs))
        video = os.path.join(tmp, "video.mp4")
        sh(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", video])
        out = os.path.join(outdir, f"{sh_spec['id']}.mp4")
        cmd, af = ["ffmpeg", "-y", "-v", "error", "-i", video], []
        n = 1
        if vo and os.path.exists(vo):
            cmd += ["-i", vo]; af.append(f"[{n}:a]apad[v]"); n += 1
        music = sh_spec.get("music")
        if music and os.path.exists(music):
            cmd += ["-stream_loop", "-1", "-i", music]; af.append(f"[{n}:a]volume=0.12[m]"); n += 1
        if not af:
            cmd += ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]; amap = f"{n}:a"
        else:
            mix = "".join(f"[{x}]" for x in (["v"] if vo and os.path.exists(vo) else []) + (["m"] if "[m]" in "".join(af) else []))
            cnt = mix.count("[")
            af.append(f"{mix}amix=inputs={cnt}:duration=first:normalize=0[a]" if cnt > 1 else f"{mix}anull[a]")
            cmd += ["-filter_complex", ";".join(af)]; amap = "[a]"
        cmd += ["-map", "0:v", "-map", amap, "-t", f"{total:.2f}", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                "-movflags", "+faststart", out]
        sh(cmd)
    return out, total

DEMO = {"source": "demo", "shorts": [{"id": "demo", "scenes": [
    {"text": "Bu bir deneme", "caption": "stüdyo render testi"},
    {"text": "Türkçe karakterler: çğıöşü ÇĞİÖŞÜ", "dur": 2.5},
    {"text": "Bitti", "caption": "yayınlamak sana kalmış"}]}]}

def main():
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(1)
    if a[0] == "--demo":
        d = tempfile.mkdtemp(); spec = DEMO; outdir = d
    else:
        job = a[0]; path = os.path.join(job, "shorts", "shorts.json")
        if not os.path.exists(path): sys.exit(f"missing {path} - run the /yt-render skill first")
        spec = json.load(open(path, encoding="utf-8")); outdir = os.path.join(job, "shorts", "out")
        os.makedirs(outdir, exist_ok=True)
    shorts = spec["shorts"]
    if "--only" in a:
        i = int(a[a.index("--only") + 1]); shorts = [shorts[i - 1]]
    for s in shorts:
        out, total = render_short(s, spec.get("source"), outdir)
        print(f"{out}  {total:.1f}s")

if __name__ == "__main__":
    main()
