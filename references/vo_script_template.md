# vo_script.txt format

This is plain text for pasting into ElevenLabs: one moment per paragraph, with no stage directions or brackets.
Spell hard names phonetically in the VO text only. On-screen captions use the real spelling. Keep a mapping table in `storyboard_final.md`.

```
When La-meen Ya-mal noticed a spider crawling on Mbappé's leg, he tackled him right away. Mbappé was so grateful that he came over to thank him.

But when kind-hearted Yamal saw these two lovers fighting, he made them hug each other to settle the beef between them.

…

What a gentleman!
```

## ElevenLabs settings (from style.md)
- A young male voice with a neutral American accent, warm and sincere storyteller tone. Never sarcastic in delivery.
- Stability 0.45 · Similarity 0.75 · Style 0.35 · Speaker boost on.
- Export WAV 44.1/48 kHz (or MP3 192k+) as **one file** named `vo_raw.wav`.
- Target pace about 200 wpm. If the ElevenLabs speed setting is available, use 1.05–1.1.

## Word budget
Each moment's words = its footage seconds × 3.3. The whole script = target length × 3.3, e.g. 33 s → about 110 words.
