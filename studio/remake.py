#!/usr/bin/env python3
"""remake.py - the first half of the studio pipeline, the part that is code.

    python3 studio/remake.py <youtube-url | transcript.srt|.vtt|.json | transcript.txt>

Makes studio/jobs/<id>/ and fills it:
    source.srt       the timed transcript (fetched, or copied from what you pasted)
    analysis.json    first-15s hook text + score, chapter boundaries, dead-air and retake report
    brief.md         where the writing half (the /yt-remake skill) records its output

It does NOT write the summary, the new angle or the script. Those are judgement, and the
/yt-remake skill does them next, reading analysis.json. Exit 2 = the link could not be read; ask
the user to paste the transcript and run this again with the file.
"""
import json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SK = os.path.join(HERE, "..", ".claude", "skills")
sys.path.insert(0, os.path.join(SK, "yt-edit"))
from deadair import load  # noqa: E402

def run(*cmd):
    r = subprocess.run(["python3", *cmd], capture_output=True, text=True)
    return (r.stdout + r.stderr).strip()

def plain_to_srt(text, path):
    """Untimed paste -> synthetic SRT at ~2.5 words/sec so the tools still run. Marked estimated."""
    words, cues, t = text.split(), [], 0.0
    for i in range(0, len(words), 8):
        chunk = " ".join(words[i:i + 8]); d = len(chunk.split()) / 2.5
        cues.append((t, t + d, chunk)); t += d
    def f(x): h, r = divmod(int(x * 1000), 3600000); m, r = divmod(r, 60000); s, ms = divmod(r, 1000); return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
    open(path, "w", encoding="utf-8").write("\n".join(f"{i}\n{f(a)} --> {f(b)}\n{x}\n" for i, (a, b, x) in enumerate(cues, 1)))

def main():
    if len(sys.argv) < 2: print(__doc__); sys.exit(1)
    src = sys.argv[1]
    meta, timed = {}, True
    if re.match(r"https?://|^[\w-]{11}$", src):
        m = re.search(r"(?:v=|youtu\.be/|shorts/|embed/)([\w-]{11})", src) or re.match(r"([\w-]{11})$", src)
        jid = m.group(1) if m else "job"
        job = os.path.join(HERE, "jobs", jid); os.makedirs(job, exist_ok=True)
        r = subprocess.run(["python3", os.path.join(HERE, "fetch_transcript.py"), src, os.path.join(job, "source.srt")],
                           capture_output=True, text=True)
        if r.returncode != 0:
            print(r.stdout.strip() or r.stderr.strip()); print("NEXT: ask the user to paste the transcript, then rerun with that file."); sys.exit(2)
        meta = json.load(open(os.path.join(job, "source.srt.meta.json")))
    else:
        if not os.path.exists(src): print("file not found:", src); sys.exit(1)
        jid = re.sub(r"\W+", "-", os.path.splitext(os.path.basename(src))[0]).strip("-") or "job"
        job = os.path.join(HERE, "jobs", jid); os.makedirs(job, exist_ok=True)
        dst = os.path.join(job, "source.srt")
        if src.endswith((".srt", ".vtt", ".json")): shutil.copy(src, dst)
        else: plain_to_srt(open(src, encoding="utf-8", errors="replace").read(), dst); timed = False
    srt = os.path.join(job, "source.srt")
    cues = load(srt)
    if len(cues) < 3: print("transcript has too few cues"); sys.exit(2)
    hook = " ".join(t for a, b, t in cues if a < 15)
    open(os.path.join(job, "hook.txt"), "w", encoding="utf-8").write(hook + "\n")
    a = {
        "id": jid, **meta, "cues": len(cues), "duration_s": round(cues[-1][1]),
        "timings": "real" if timed else "ESTIMATED (pasted text had no timestamps)",
        "hook_first_15s": hook,
        "hook_score": run(os.path.join(SK, "yt-script", "hookscore.py"), "--hook", hook),
        "chapters": run(os.path.join(SK, "yt-chapters", "chapters.py"), srt, "--target", "8"),
        "deadair": run(os.path.join(SK, "yt-edit", "deadair.py"), srt),
    }
    json.dump(a, open(os.path.join(job, "analysis.json"), "w"), ensure_ascii=False, indent=1)
    brief = os.path.join(job, "brief.md")
    if not os.path.exists(brief):
        open(brief, "w", encoding="utf-8").write(
            f"# {meta.get('title') or jid}\n\nKaynak: {meta.get('url', src)}\nSüre: {a['duration_s']} sn · zamanlama: {a['timings']}\n\n"
            "## 1. Özet\n\n## 2. Seçilen açı\n\n## 3. Paket\n(hook, senaryo, başlık+küçük resim, bölümler, açıklama, Shorts)\n\n## 4. Üretim notu\n")
    print(f"job: {job}\ncues: {len(cues)}  duration: {a['duration_s']}s  timings: {a['timings']}\n"
          f"files: source.srt hook.txt analysis.json brief.md\nNEXT: follow .claude/skills/yt-remake/SKILL.md")

if __name__ == "__main__":
    main()
