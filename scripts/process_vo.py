"""Stage 6: tighten, speed-fit, normalise an ElevenLabs VO and extract word timestamps.

usage: python -I process_vo.py <vo_raw> <out_dir> [--script vo_script.txt] [--target SEC]
                                [--max-speed 1.15] [--max-pause 0.35] [--model small]
outputs: vo_final.wav, vo_words.json, vo_report.md
"""
import argparse, json, os, re, subprocess, difflib
import sys
import numpy as np

sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # -I ignores PYTHONIOENCODING
SR = 48000


def ff(args, inp=None):
    return subprocess.run(["ffmpeg", "-v", "error", "-y"] + args, input=inp, capture_output=True)


def decode(path, sr=SR):
    r = ff(["-i", path, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"])
    return np.frombuffer(r.stdout, dtype=np.float32).copy()


def encode(x, path, filt=None):
    args = ["-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-"]
    if filt: args += ["-af", filt]
    args += ["-c:a", "pcm_s16le", path]
    r = ff(args, x.astype(np.float32).tobytes())
    if r.returncode: raise RuntimeError(r.stderr.decode(errors="replace"))


def silences(x, thr_db=-40, min_len=0.12):
    win = int(0.01 * SR); n = len(x) // win
    rms = np.sqrt(np.mean(x[: n * win].reshape(n, win) ** 2, axis=1) + 1e-12)
    quiet = 20 * np.log10(rms) < thr_db
    out, start = [], None
    for i, q in enumerate(np.append(quiet, False)):
        if q and start is None: start = i
        if not q and start is not None:
            if (i - start) * 0.01 >= min_len: out.append((start * win, i * win))
            start = None
    return out


def tighten(x, max_pause, keep):
    sil = silences(x); pieces, pos, pauses = [], 0, []
    for a, b in sil:
        L = (b - a) / SR
        if a == 0:  # leading
            pieces.append(x[pos:a]); pos = max(a, b - int(0.05 * SR)); continue
        if b >= len(x) - int(0.02 * SR):  # trailing
            pieces.append(x[pos:a + int(0.05 * SR)]); pos = len(x); break
        pauses.append(round(L, 2))
        if L > max_pause:
            h = int(keep * SR / 2)
            pieces.append(x[pos:a + h]); pos = b - h
    pieces.append(x[pos:])
    return np.concatenate(pieces), pauses


def loudness(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True, errors="replace")
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1]) if m else None


def words_of(text):
    return re.findall(r"[a-z0-9']+", text.lower().replace("-", ""))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("vo"); ap.add_argument("out")
    ap.add_argument("--script"); ap.add_argument("--target", type=float)
    ap.add_argument("--max-speed", type=float, default=1.15)
    ap.add_argument("--max-pause", type=float, default=0.35)
    ap.add_argument("--keep-pause", type=float, default=0.30)
    ap.add_argument("--model", default="small")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)

    raw = decode(a.vo); d0 = len(raw) / SR
    tight, pauses = tighten(raw, a.max_pause, a.keep_pause); d1 = len(tight) / SR

    # pace estimate needs words -> quick transcript of tightened audio
    from faster_whisper import WhisperModel
    model = WhisperModel(a.model, device="cpu", compute_type="int8")
    nwords = sum(len(s.text.split()) for s in model.transcribe(decode_arr(tight), vad_filter=False)[0])
    wpm1 = nwords / d1 * 60

    speed, note = 1.0, ""
    if a.target and d1 > a.target - 0.5:
        speed = min(a.max_speed, d1 / (a.target - 0.5))
        if d1 / speed > a.target - 0.5:
            over = d1 / speed - (a.target - 0.5)
            note = (f"VO + 0.5 s tail is still {over:.1f}s over the target at max speed: "
                    f"cut about {int(over * wpm1 * speed / 60) + 1} words.")
    elif not a.target and wpm1 < 185:
        speed = min(a.max_speed, 200 / wpm1)
    speed = round(speed, 3)

    tmp = os.path.join(a.out, "_tight.wav"); encode(tight, tmp)
    chain = (f"atempo={speed}," if speed != 1.0 else "") + \
            "highpass=f=80,deesser,acompressor=threshold=-20dB:ratio=3:attack=5:release=80," \
            "loudnorm=I=-14:TP=-1.5:LRA=7"
    final = os.path.join(a.out, "vo_final.wav")
    r = ff(["-i", tmp, "-af", chain, "-ar", str(SR), "-c:a", "pcm_s16le", final])
    if r.returncode: raise RuntimeError(r.stderr.decode(errors="replace"))
    os.remove(tmp)
    # single-pass loudnorm undershoots on short VO: correct the residual with gain + limiter
    lu = loudness(final)
    if lu is not None and abs(lu + 14) > 0.5:
        tmp2 = os.path.join(a.out, "_gain.wav")
        os.replace(final, tmp2)
        r = ff(["-i", tmp2, "-af", f"volume={-14 - lu:.2f}dB,alimiter=limit=0.84:level=false",
                "-c:a", "pcm_s16le", final])
        if r.returncode: raise RuntimeError(r.stderr.decode(errors="replace"))
        os.remove(tmp2)

    fin = decode(final, 16000)
    segs, _ = model.transcribe(fin, word_timestamps=True, vad_filter=False)
    words = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in s.words]
    json.dump(words, open(os.path.join(a.out, "vo_words.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    d2 = len(fin) / 16000; wpm2 = len(words) / d2 * 60; lufs = loudness(final)

    rep = ["# VO report", "",
           f"- raw: {d0:.2f}s → tightened: {d1:.2f}s → final: {d2:.2f}s",
           f"- speed factor: {speed}x · pace: {wpm1:.0f} → {wpm2:.0f} wpm",
           f"- loudness: {lufs} LUFS (VO stem target -14)",
           f"- pauses found (s): {pauses}",
           f"- target: {a.target or '—'} s. {note}"]
    if a.script and os.path.exists(a.script):
        exp = words_of(open(a.script, encoding="utf-8").read()); got = words_of(" ".join(w["w"] for w in words))
        diff = [f"  - script `{' '.join(exp[i1:i2])}` → heard `{' '.join(got[j1:j2])}`"
                for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, exp, got).get_opcodes()
                if op != "equal" and "".join(exp[i1:i2]) != "".join(got[j1:j2])]  # ignore spacing-only diffs
        rep += ["", f"## Script vs heard ({len(diff)} differences, often mispronounced names)"] + (diff or ["  - none"])
    open(os.path.join(a.out, "vo_report.md"), "w", encoding="utf-8").write("\n".join(rep) + "\n")
    print("\n".join(rep))


def decode_arr(x):
    """resample 48k float array to 16k for whisper"""
    r = ff(["-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ar", "16000", "-f", "f32le", "-"], x.astype(np.float32).tobytes())
    return np.frombuffer(r.stdout, dtype=np.float32).copy()


if __name__ == "__main__":
    main()
