"""Analyze user clips for Stage 4 (watch & lock).

usage: python -I analyze_clips.py <clips_dir> <work_dir> [--scene 0.3]
For every *.mp4/*.mov/*.mkv/*.webm in clips_dir it writes, under work_dir:
  <name>_sheet.jpg   1 fps contact sheet with timecodes (7 columns)
  analysis.json      size, fps, duration, cut times, shot lengths, luma/sat averages
  analysis.md        human-readable summary
"""
import argparse, json, os, re, subprocess, sys, glob

sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # -I ignores PYTHONIOENCODING


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def probe(f):
    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
             "stream=width,height,r_frame_rate:format=duration", "-of", "json", f])
    j = json.loads(r.stdout)
    s = j["streams"][0]; num, den = s["r_frame_rate"].split("/")
    return int(s["width"]), int(s["height"]), float(num) / float(den), float(j["format"]["duration"])


def cuts(f, thr):
    r = run(["ffmpeg", "-hide_banner", "-i", f, "-vf", f"select='gt(scene,{thr})',showinfo", "-an", "-f", "null", "-"])
    return [round(float(x), 3) for x in re.findall(r"pts_time:([\d.]+)", r.stderr)]


def stats(f):
    r = run(["ffmpeg", "-hide_banner", "-i", f, "-vf", "fps=2,signalstats,metadata=print:file=-", "-an", "-f", "null", "-"])
    d = {}
    for k, v in re.findall(r"lavfi\.signalstats\.(YAVG|SATAVG)=([\d.]+)", r.stdout):
        d.setdefault(k, []).append(float(v))
    return {k: round(sum(v) / len(v), 1) for k, v in d.items()}


def sheet(f, out, dur):
    rows = max(1, int(dur // 7) + 1)
    run(["ffmpeg", "-v", "error", "-y", "-i", f, "-vf",
         f"fps=1,scale=180:-2,tile=7x{rows}", "-frames:v", "1", out])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("clips"); ap.add_argument("work"); ap.add_argument("--scene", type=float, default=0.3)
    a = ap.parse_args()
    os.makedirs(a.work, exist_ok=True)
    files = sorted(sum([glob.glob(os.path.join(a.clips, e)) for e in ("*.mp4", "*.mov", "*.mkv", "*.webm")], []))
    if not files:
        sys.exit("no clips found in " + a.clips)
    res, md = {}, ["# Clip analysis", "", "| clip | size | fps | dur | shots | cuts (s) | luma | sat | flags |", "|---|---|---|---|---|---|---|---|---|"]
    for f in files:
        n = os.path.splitext(os.path.basename(f))[0]
        w, h, fps, dur = probe(f); c = cuts(f, a.scene); st = stats(f)
        bounds = [0.0] + c + [dur]
        shots = [round(b - a_, 2) for a_, b in zip(bounds, bounds[1:])]
        flags = []
        if min(w, h) < 720: flags.append("low-res <720p")
        if dur < 4: flags.append("very short")
        if fps < 24: flags.append("low fps")
        sheet(f, os.path.join(a.work, n + "_sheet.jpg"), dur)
        res[n] = {"file": f, "w": w, "h": h, "fps": round(fps, 3), "dur": round(dur, 2), "cuts": c, "shots": shots, **st, "flags": flags}
        md.append(f"| {n} | {w}x{h} | {fps:.2f} | {dur:.1f} | {len(shots)} | {' '.join(map(str, c))} | {st.get('YAVG','')} | {st.get('SATAVG','')} | {', '.join(flags)} |")
        print(n, w, h, round(dur, 1), "shots", len(shots), flags, flush=True)
    json.dump(res, open(os.path.join(a.work, "analysis.json"), "w", encoding="utf-8"), indent=1)
    open(os.path.join(a.work, "analysis.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")


if __name__ == "__main__":
    main()
