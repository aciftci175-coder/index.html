#!/usr/bin/env python3
"""pipeline.py - show where every job stands.   python3 studio/pipeline.py [new <id>]

Stages: 1 tara (source.srt)  2 analiz (analysis.json)  3 paket (brief.md filled)
        4 shorts.json        5 render (shorts/out/*.mp4)
`new <id>` copies jobs/_template to jobs/<id>.
"""
import os, shutil, sys, glob
J = os.path.join(os.path.dirname(os.path.abspath(__file__)), "jobs")
if len(sys.argv) > 2 and sys.argv[1] == "new":
    d = os.path.join(J, sys.argv[2])
    if os.path.exists(d): sys.exit(f"{d} exists")
    shutil.copytree(os.path.join(J, "_template"), d); print("created", d); sys.exit()
for n in sorted(os.listdir(J)):
    d = os.path.join(J, n)
    if n.startswith((".", "_")) or not os.path.isdir(d): continue
    b = os.path.join(d, "brief.md")
    filled = os.path.exists(b) and "## 1. Özet" in open(b, encoding="utf-8").read() and "Tek cümle vaat:\n" not in open(b, encoding="utf-8").read()
    st = [os.path.exists(d + "/source.srt"), os.path.exists(d + "/analysis.json"), filled,
          os.path.exists(d + "/shorts/shorts.json"), bool(glob.glob(d + "/shorts/out/*.mp4"))]
    print(f"{n:14}", " ".join(("[x]" if s else "[ ]") + l for s, l in zip(st, ["tara", "analiz", "paket", "shorts.json", "render"])))
