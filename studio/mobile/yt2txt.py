#!/usr/bin/env python3
"""yt2txt.py - a YouTube .vtt caption file -> compact timed text you can paste into the chat.

    python3 yt2txt.py captions.vtt [url] [title]  > transcript.txt

Output is one line per ~6 seconds:  [m:ss] words...   (the studio tools read this format).
Standalone on purpose (stdlib only): it runs on the phone, where the rest of the repo is not.
YouTube's auto-captions roll - every cue repeats the previous line - so only new lines are kept.
"""
import re, sys

def sec(x):
    p = [float(i) for i in x.split(":")]
    return p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else p[0] * 60 + p[1]

def mmss(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60}:{t % 60:02d}"

def cues(vtt):
    out, prev = [], []
    for blk in re.split(r"\n\n+", vtt.replace("\r", "")):
        m = re.search(r"([\d:.]+)\s*-->\s*([\d:.]+)", blk)
        if not m: continue
        a, b = sec(m.group(1)), sec(m.group(2))
        lines = [re.sub(r"<[^>]+>", "", l).strip() for l in blk.splitlines() if "-->" not in l]
        lines = [l for l in lines if l and not l.startswith(("WEBVTT", "Kind:", "Language:"))]
        new = [l for l in lines if l not in prev]
        prev = lines or prev
        if b - a >= 0.1 and new: out.append((a, " ".join(new)))
    return out

def main():
    if len(sys.argv) < 2: print(__doc__); sys.exit(1)
    cs = cues(open(sys.argv[1], encoding="utf-8", errors="replace").read())
    if not cs: print("no captions found"); sys.exit(2)
    if len(sys.argv) > 2: print("# " + sys.argv[2])
    if len(sys.argv) > 3: print("# " + sys.argv[3])
    start, buf = cs[0][0], []
    for a, t in cs:
        if buf and a - start >= 6:
            print(f"[{mmss(start)}] {' '.join(buf)}"); start, buf = a, []
        buf.append(t)
    if buf: print(f"[{mmss(start)}] {' '.join(buf)}")

if __name__ == "__main__":
    main()
