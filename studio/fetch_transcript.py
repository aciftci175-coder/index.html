#!/usr/bin/env python3
"""fetch_transcript.py - YouTube link in, timed SRT out.

    python3 studio/fetch_transcript.py <url> <out.srt> [--lang tr,en]

Tries yt-dlp if it is installed, then falls back to reading the watch page with the standard
library only. Exit codes: 0 ok, 2 could not fetch (the caller should ask the user for a pasted
transcript). Writes <out.srt> and <out.srt>.meta.json (id, title) on success.
"""
import json, re, shutil, subprocess, sys, tempfile, os, urllib.request, html

UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36",
      "Accept-Language": "en-US,en;q=0.9"}

def video_id(u):
    m = re.search(r"(?:v=|youtu\.be/|shorts/|embed/)([\w-]{11})", u)
    return m.group(1) if m else (u if re.fullmatch(r"[\w-]{11}", u) else None)

def ts(t):
    h, r = divmod(int(t * 1000), 3600000); m, r = divmod(r, 60000); s, ms = divmod(r, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def vtt_to_srt(vtt):
    out, n = [], 0
    for blk in re.split(r"\n\s*\n", vtt):
        m = re.search(r"([\d:.]+)\s*-->\s*([\d:.]+)", blk)
        if not m: continue
        text = " ".join(l for l in blk.splitlines() if "-->" not in l and l.strip() and not l.startswith(("WEBVTT", "Kind:", "Language:")))
        text = re.sub(r"<[^>]+>", "", text).strip()
        if not text: continue
        n += 1
        out.append(f"{n}\n{m.group(1).replace('.', ',')} --> {m.group(2).replace('.', ',')}\n{text}\n")
    return "\n".join(out)

def via_ytdlp(url, vid, langs):
    if not shutil.which("yt-dlp"): return None
    d = tempfile.mkdtemp()
    subprocess.run(["yt-dlp", "--skip-download", "--write-subs", "--write-auto-subs", "--sub-langs",
                    ",".join(l + ".*" for l in langs), "--sub-format", "vtt", "-o", f"{d}/%(id)s", url],
                   capture_output=True, text=True, timeout=180)
    files = sorted(f for f in os.listdir(d) if f.endswith(".vtt"))
    if not files: return None
    title = ""
    r = subprocess.run(["yt-dlp", "--skip-download", "--print", "%(title)s", url], capture_output=True, text=True)
    if r.returncode == 0: title = r.stdout.strip()
    return vtt_to_srt(open(os.path.join(d, files[0]), encoding="utf-8").read()), title

def via_page(vid, langs):
    req = urllib.request.Request(f"https://www.youtube.com/watch?v={vid}&hl=en", headers=UA)
    page = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "replace")
    t = re.search(r'<meta name="title" content="([^"]*)"', page)
    title = html.unescape(t.group(1)) if t else ""
    m = re.search(r'"captionTracks":(\[.*?\])', page)
    if not m: return None
    tracks = json.loads(m.group(1))
    def rank(tr):
        code = tr.get("languageCode", "")
        lang = langs.index(code[:2]) if code[:2] in langs else 99
        return (lang, tr.get("kind") == "asr")
    tr = sorted(tracks, key=rank)[0]
    req = urllib.request.Request(tr["baseUrl"].replace("\\u0026", "&") + "&fmt=json3", headers=UA)
    data = json.loads(urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "replace"))
    cues = []
    for ev in data.get("events", []):
        txt = "".join(s.get("utf8", "") for s in ev.get("segs", [])).replace("\n", " ").strip()
        if txt and "tStartMs" in ev:
            a = ev["tStartMs"] / 1000; b = a + ev.get("dDurationMs", 2000) / 1000
            cues.append((a, b, txt))
    if not cues: return None
    return "\n".join(f"{i}\n{ts(a)} --> {ts(b)}\n{x}\n" for i, (a, b, x) in enumerate(cues, 1)), title

def main():
    a = sys.argv[1:]
    langs = (a[a.index("--lang") + 1] if "--lang" in a else "tr,en").split(",")
    pos = [x for x in a if not x.startswith("--") and x not in langs]
    if len(pos) < 2: print(__doc__); sys.exit(1)
    url, out = pos[0], pos[1]
    vid = video_id(url)
    if not vid: print("not a YouTube link"); sys.exit(2)
    res, err = None, ""
    for fn in (lambda: via_ytdlp(url, vid, langs), lambda: via_page(vid, langs)):
        try:
            res = fn()
        except Exception as e:  # network blocked, page layout changed, no captions
            err = f"{type(e).__name__}: {e}"
        if res: break
    if not res:
        print(f"could not fetch captions for {vid} ({err or 'no caption track'})"); sys.exit(2)
    srt, title = res
    open(out, "w", encoding="utf-8").write(srt)
    json.dump({"id": vid, "title": title, "url": url}, open(out + ".meta.json", "w"), ensure_ascii=False)
    print(f"ok {vid} {title}")

if __name__ == "__main__":
    main()
