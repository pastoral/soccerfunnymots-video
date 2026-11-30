# VO processing (Stage 6)

Run: `python -I scripts/process_vo.py <vo_raw> <out_dir> [--script vo_script.txt] [--target SECONDS] [--max-speed 1.15]`

Steps the script performs:
1. **Decode** to 48 kHz mono float with ffmpeg.
2. **Tighten pauses.** Find silences (-40 dB, ≥0.12 s) and shorten every pause longer than 0.35 s to 0.30 s. Leading and trailing silence are cut to 0.05 s, so the VO starts on frame 0. Pauses are shortened, never removed, so words don't collide.
3. **Speed fit.** If `--target` is given and the tightened VO is longer, apply `atempo` (pitch kept) up to `--max-speed` (default 1.15). If even that isn't enough, the report says how many words to cut. With no target, speed up only if the pace is under 185 wpm (to about 200 wpm).
4. **Normalise.** Two-pass `loudnorm` I=-14 LUFS, TP=-1.5 dB for the VO stem. The final mix with music lands at about -13.
5. **Light cleanup.** `highpass=80`, `deesser`, and a gentle `acompressor` (ratio 3, threshold -20 dB).
6. **Word timestamps.** faster-whisper `small`, `word_timestamps=True`. Audio is passed as a numpy float array decoded by ffmpeg; this avoids the PyAV `metadata_errors` bug in this environment. Writes `vo_words.json` = `[{"w","s","e"}]`.
7. **Report** (`vo_report.md`): durations before and after, speed factor, wpm, LUFS, pause list, and a word diff against the script. Missing, extra or misheard words usually mean a mispronounced name.

Outputs: `vo_final.wav`, `vo_words.json`, `vo_report.md`.

Captions: group `vo_words.json` into cards of 1–2 words (break at punctuation and before stressed nouns). Each card switches on its first word's `s`.
Cuts: snap to the gaps between sentences (`e` of a word ending in .!? → `s` of the next word).
