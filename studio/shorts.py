#!/usr/bin/env python3
"""shorts.py - find the Shorts already inside a long video, from its timed transcript.

    python3 studio/shorts.py studio/jobs/<id>            # uses <id>/source.srt, writes shorts.json
    python3 studio/shorts.py transcript.srt --top 5 --min 20 --max 55

A Short must survive without the video around it. For every 20-55 s span it checks:
  OPENS   starts on a complete thought (capital letter, not "and / but / so / this / it ...")
  ENDS    ends on a finished sentence, not a trail-off
  TURN    contains a contrast, a question or a number (a claim, then something that complicates it)
  PACE    speech density in a natural range, no long dead gaps, no filler cues
  HOOK    the opening sentence run through hookscore.py (a heuristic, not a promise)
Picks the best non-overlapping spans and prints cut commands. It does not touch media.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SK = os.path.join(HERE, "..", ".claude", "skills")
sys.path.insert(0, os.path.join(SK, "yt-edit")); sys.path.insert(0, os.path.join(SK, "yt-script"))
from deadair import load  # noqa: E402
import hookscore  # noqa: E402

DEPENDENT = re.compile(r"^(and|but|so|because|which|that|this|these|those|it|they|he|she|then|also|or|"
                       r"however|anyway|yeah|okay|ok|right|well|ve|ama|ve|çünkü|yani|bu|şu|o|onlar)\b", re.I)
TURN = re.compile(r"\b(but|however|except|until|instead|actually|although|yet|ama|fakat|ancak|oysa)\b|\?|\d", re.I)
FILLER = re.compile(r"^[\s,.-]*((um+|uh+|er+|so|okay|ok|yeah|like|anyway|basically|you know)[\s,.-]*)+$", re.I)

def sentences(cues, gap=0.8):
    """Merge cues into sentence units: (start, end, text, max_internal_gap)."""
    out, cur = [], None
    for a, b, t in cues:
        if FILLER.match(t):
            if cur: out.append(cur); cur = None
            continue
        if cur and a - cur[1] > gap:
            out.append(cur); cur = None
        if cur is None: cur = [a, b, t, 0.0]
        else: cur[3] = max(cur[3], a - cur[1]); cur[1] = b; cur[2] += " " + t
        if re.search(r"[.!?…]['\")\]]?$", t.strip()): out.append(cur); cur = None
    if cur: out.append(cur)
    return out

def split_sent(t):
    return [x for x in re.split(r"(?<=[.!?…])\s+", t.strip()) if x]

def mmss(t):
    t = int(t); return f"{t // 60}:{t % 60:02d}" if t < 3600 else f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}"

def hms(t):
    t = int(round(t)); return f"{t // 3600:02d}:{t % 3600 // 60:02d}:{t % 60:02d}"

def score_span(S, i, j):
    first, last = split_sent(S[i][2])[0], split_sent(S[j][2])[-1]
    text = " ".join(s[2] for s in S[i:j + 1]); dur = S[j][1] - S[i][0]
    words = len(text.split()); wps = words / dur if dur else 0
    gaps = max([S[k + 1][0] - S[k][1] for k in range(i, j)] + [0])
    inner = max(S[k][3] for k in range(i, j + 1))
    opens = 0 if DEPENDENT.match(first) else (100 if first[:1].isupper() or not first[:1].isalpha() else 60)
    ends = 100 if re.search(r"[.!?…]['\")\]]?$", last) else 30
    turn = min(100, 40 * len(TURN.findall(text)))
    pace = 100 if 2.0 <= wps <= 3.6 else 60 if 1.5 <= wps <= 4.2 else 20
    if max(gaps, inner) > 1.5: pace = max(0, pace - 40)
    hs = hookscore.score(first)[1]
    total = round(0.25 * opens + 0.2 * ends + 0.2 * turn + 0.15 * pace + 0.2 * hs)
    return {"score": total, "opens": opens, "ends": ends, "turn": turn, "pace": pace, "hook": hs,
            "words": words, "dur": round(dur, 1)}

def find(cues, lo, hi, top):
    S = sentences(cues)
    cands = []
    for i in range(len(S)):
        for j in range(i, len(S)):
            dur = S[j][1] - S[i][0]
            if dur > hi: break
            if dur < lo: continue
            cands.append((score_span(S, i, j), i, j))
    cands.sort(key=lambda c: -c[0]["score"])
    picked, used = [], []
    for sc, i, j in cands:
        a, b = S[i][0], S[j][1]
        if any(a < ub and b > ua for ua, ub in used): continue
        used.append((a, b)); picked.append((sc, i, j))
        if len(picked) >= top: break
    picked.sort(key=lambda c: S[c[1]][0])
    out = []
    for n, (sc, i, j) in enumerate(picked, 1):
        a, b = S[i][0], S[j][1]
        out.append({"n": n, "start": round(a, 2), "end": round(b, 2), "tc": f"{mmss(a)}-{mmss(b)}",
                    "first_line": split_sent(S[i][2])[0], "last_line": split_sent(S[j][2])[-1], **sc})
    return out

def cut_cmd(src, s, e, n):
    return (f'ffmpeg -ss {hms(s)} -to {hms(e)} -i {src} -vf "crop=ih*9/16:ih,scale=1080:1920" '
            f'-c:v libx264 -crf 18 -c:a aac short_{n}.mp4')

def main():
    a = sys.argv[1:]
    def opt(k, d): return type(d)(a[a.index(k) + 1]) if k in a else d
    lo, hi, top = opt("--min", 20.0), opt("--max", 55.0), opt("--top", 5)
    pos = [x for i, x in enumerate(a) if not x.startswith("--") and (i == 0 or not a[i - 1].startswith("--"))]
    if not pos or not os.path.exists(pos[0]): print(__doc__); sys.exit(1)
    p = pos[0]; job = p if os.path.isdir(p) else os.path.dirname(os.path.abspath(p))
    srt = os.path.join(p, "source.srt") if os.path.isdir(p) else p
    cues = load(srt)
    if len(cues) < 6: print("too few cues"); sys.exit(2)
    res = find(cues, lo, hi, top)
    est = os.path.exists(os.path.join(job, "analysis.json")) and "ESTIMATED" in open(os.path.join(job, "analysis.json")).read()
    json.dump(res, open(os.path.join(job, "shorts.json"), "w"), ensure_ascii=False, indent=1)
    print(f"{len(res)} Short adayı  ({lo:.0f}-{hi:.0f} sn){'  [zamanlar TAHMİNİ]' if est else ''}\n")
    for r in res:
        print(f"#{r['n']}  {r['tc']}  {r['dur']}s  skor {r['score']}  (açılış {r['opens']} · bitiş {r['ends']} · dönüş {r['turn']} · tempo {r['pace']} · hook {r['hook']})")
        print(f"    ilk : {r['first_line']}\n    son : {r['last_line']}")
        print(f"    kes : {cut_cmd('video.mp4', r['start'], r['end'], r['n'])}\n")
    if not res: print("Bu aralıkta kendi başına duran bölüm bulunamadı. --min/--max'i gevşet.")

if __name__ == "__main__":
    main()
