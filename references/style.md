# SoccerFunnyMots Style: Edit + Storytelling Reference

> A reusable reference for Claude. It was reverse-engineered from 13 reference Shorts (30 fps frames, ffmpeg cut/loudness/colour stats, Whisper transcripts).
> The full detail is in `soccerfunnymots_video_edit_guideline.docx` and `soccerfunnymots_story_telling_guideline.docx`.
> **Roles:** Claude writes the ideas, storyboard and clip list, processes the VO, and edits. The user picks the idea, finds the clips, and makes the VO in ElevenLabs.
> To change any setting, name the parameter, e.g. `caption.size=56px`, `tone.roastLevel=4`, `layout.mode=full-bleed`.
> Run the workflow with the skill **`/soccerfunnymots-video`**.

---

## 1. Production workflow (hybrid; approval gate = ⛔)

| # | Stage | Who | Output (in `%VIDEO_WORK_ROOT%\<project title>\`) |
|---|---|---|---|
| 0 | **10 video ideas**: from the user's topic, or trending picks. Each has 3–5 real, web-verified moments ⛔ | Claude | `00_ideas.md` |
| 1 | User picks 1 idea and sets parameters (`moments.count` 3–5, layout, ambient, capsule…) | User | — |
| 2 | **Draft storyboard + clip list** with title, match, date and minute, what must be visible, angle, search terms and sources ⛔ | Claude | `01_storyboard\storyboard_draft.md`, `clip_list.md` |
| 3 | User finds the clips and saves them to `02_clips\M<n>_*.mp4` | User | clips |
| 4 | **Watch and lock**: analyse the clips, set exact in/out points, rewrite the VO to match the real action and timing, request replacements if needed ⛔ | Claude | `storyboard_final.md`, `vo_script.txt` |
| 5 | User generates the VO in ElevenLabs as one file | User | `03_vo\vo_raw.wav` |
| 6 | **VO processing**: tighten pauses, speed-fit 1.0–1.15x, normalise, word timestamps, mispronunciation check | Claude | `vo_final.wav`, `vo_words.json`, `vo_report.md` |
| 7 | **Edit in HyperFrames**: layout, grade and ambient, captions, overlays, inserts, free music and SFX, mix at -13 LUFS | Claude | `04_project\` |
| 8 | **Check, render, review** (one revision round) plus title, description and hashtags ⛔ | Claude / User | `05_render\<slug>.mp4`, `publish.md` |
| 9 | **Thumbnails**: 3 options from different moments, generated in Google Flow (nano2, 9:16), house-style text added; user picks one ⛔ | Claude / User | `06_thumbnails\`, `05_render\thumb_*.png`, Thumbnails section in `publish.md` |

The VO is recorded **after** the clips are locked, because every joke must describe action that really happens in the footage.

### Input checklist (ask the user if missing)
- [ ] Topic, or permission for Claude to pick trending topics for the 10 ideas
- [ ] `moments.count` (3–5) and any parameter overrides
- [ ] Clips at 720p or higher, with no big watermark or face-cam over the action
- [ ] Player names: correct spelling, plus phonetic hints for the TTS

---

## 2. Edit defaults

| Area | Default (measured) | Range / options |
|---|---|---|
| Canvas | 1080x1920, 30 fps, 9:16 | 720p–1080p; 25/30/60 fps |
| **Moments (`moments.count`)** | **3** | **min 3 – max 5**, which drives the storyboard (Section 2a) |
| Length | follows the moment count: 3 → 30–36 s · 4 → 40–48 s · 5 → 50–58 s | — |
| Intro / outro | VO on frame 0 with no title card; end 0.5 s after the tag line with no CTA | tail 0.2–1.5 s |
| **Layout (`layout.mode`), per video, moment or scene** | `auto` | `full-bleed` (full canvas: crop to fill 9:16, no bands) · `blur-band` (fg clip in band y 15%→84%; bg = same clip scaled to cover 9:16 at about 2.5x zoom, blur 14 px, brightness 0.85) · `auto` (Claude picks per shot) |
| **Ambient colour (`ambient.color`)** | `none` | Section 2b presets or any hex; set globally or per moment |
| Cut rhythm | avg shot 2.8 s; cut on VO clause boundaries; hard cuts | 1.5–5 s; word/clause/beat snap |
| Moment change | hard cut (accent: 12-frame green/white flash, max 1 per video) | hard / flash / whip |
| Angle flow per moment | wide → 1–3 replays/tighter → reaction close-up on the punchline | — |
| Punch-in | 1.5x, hard cut (or 8-frame expo.out push) | 1.2–2.5x |
| Magnifier lens | 2x circle, 45% width, rest of frame darkened | 1.5–3x |
| Slow-mo / hold | 0.5x on key contact; hold reaction under the tag | 0.25–0.75x |
| Grade | sat 1.25, contrast 1.10, +0.03 bright, sharpen 0.6 (refs: luma avg ≈123, sat ≈40) | sat 1.0–1.5 |
| Joke grades | night/moon: bright 0.35 + teal; alarm: #FF5A1F tint 1 s | on/off |
| **Captions** | 1–2 words per card, hard switch on the spoken word; Poppins 800, 48 px, white, 3 px black stroke, soft shadow; centred at y 52%; lowercase as spoken | 1–4 words; 40–72 px; pop 1.15→1 |
| Red circle | ring #E00000, 12 px stroke, tracked, on the noun's word, 1–3 s | draw-on / pulse |
| Red arrow | solid #E01010, about 12% width, diagonal to the object | — |
| Name tag | black box, white text about 52 px, green ▼ #22DD44 pointer, tracked above the head | box / pill |
| Emoji | 😍 😴 🤯 😂 above the head, 10–12% width, pop scale 0→1.15→1 in 5 frames | any |
| Fake dialogue | in quotes, yellow #FFE135 / magenta #E040FB, black stroke, meme spelling ("thank u daddy"), above the speaker | 2 colours = 2 speakers |
| **Text background (`dialogue.bg`, `caption.bg`)** | `none` (outline + shadow, as in the references) | `capsule`: rounded pill in a contrasting colour at **75% transparency** (alpha 0.25), with the outline reduced to 1.5 px (Section 2c) |
| Meme inserts | AI images (player as a clown), PNG props (moon), green-screen loops, cut in on the exact word for 1–2 s | — |
| Motion level | minimal: on/off switches, only emoji pops and pushes eased | minimal / medium / heavy |
| Watermark | handle text, centre, y 71%, white 45% opacity, whole video | 0.2–0.7 |
| Mix | -13 LUFS integrated (refs -11 to -17, LRA 1.6–4.2), heavy compression | -16 to -11 |
| Music | continuous, about 7 dB under the VO, never silent; mood wholesome-ironic (soft piano / music box / pizzicato) | epic / quirky / phonk |
| Match audio | muted | -18 dB bed / spot-in |
| SFX | sparse 0–3 (whoosh on flash, pop on emoji) | 0–10 |

### 2a. Storyboard by number of moments (min 3, max 5)
| `moments.count` | Length | Words | Storyboard |
|---|---|---|---|
| 3 (default) | 30–36 s | ≈ 100–115 | M1 hook (most absurd gag) → M2 escalation → M3 payoff + tag |
| 4 | 40–48 s | ≈ 135–150 | M1 hook → M2 → M3 twist (other side "returns the favour") → M4 payoff + tag |
| 5 | 50–58 s | ≈ 165–185 | M1 hook → M2 → M3 + mid-tag → M4 twist → M5 payoff + tag; one colour-flash at M3→M4; callback to M1 |

Each moment is one scene block (wide → replay/tight → reaction). Each storyboard row covers: **moment # · clip in/out · VO lines · layout · ambient colour · overlays · dialogue text and background · insert · transition out.** If there are fewer usable moments than `moments.count`, ask for more clips; don't pad.

Per-moment overrides:
```
layout.mode = auto        ambient.color = none
layout.M1 = full-bleed    ambient.M2 = cool-night
layout.M3.S2 = blur-band  dialogue.bg = capsule
```

### 2b. Ambient colour presets
A mood tint over the frame (blend: soft-light). In blur-band layout it colours the blurred bands more strongly than the foreground.

| Preset | Colour | fg / bg strength | Use for |
|---|---|---|---|
| `none` (default) | — | 0 / 0 | pure broadcast look |
| `neon-pitch` | #39FF14 | 8% / 25% | energetic "awesome" moments |
| `warm-wholesome` | #FFB347 | 10% / 30% | kind moments, hugs, fans |
| `cool-night` | #1E90FF→teal | 15% / 35% | moon, heaven, nap gags |
| `love-pink` | #FF4FA3 | 10% / 30% | "couple" or dream-hug moments |
| `alarm-red` | #FF2E2E | 12% / 35% | cards, bug/spider "rescues" |
| `club-colour` | team primary | 8% / 30% | club or rivalry videos |
| `custom` | any hex | 0–30% / 0–60% | — |

Other parameters: `ambient.blend` = soft-light / overlay / color / multiply · `ambient.transition` = cut / 10-frame crossfade. Above about 20% fg strength, jersey colours start to shift.

### 2c. Fake-dialogue and caption background
| Option | Spec |
|---|---|
| `none` (default) | text + 3 px black stroke + shadow 0 2px 4px #0009 |
| `capsule` | `border-radius:999px; padding:6px 22px; background: <contrast colour> at alpha 0.25 (75% transparent)`; stroke 1.5 px |

Contrast pairs: yellow #FFE135 → black or navy #1A1A6E capsule · magenta #E040FB → black or deep green #0B3D2E · white caption → black or red #C61010. Over very bright grass a 25%-opaque capsule adds only a little contrast; if text gets hard to read, raise `capsule.transparency` to 40–60% (alpha 0.4–0.6).
```css
.dlg.capsule,.cap.capsule{background:rgba(0,0,0,.25);border-radius:999px;padding:6px 22px;
  -webkit-text-stroke:1.5px #000;display:inline-block}
```

### HyperFrames track layout
```
0 bg-video   same clip, cover, scale(2.5) blur(14px) brightness(.85) saturate(1.25), muted
1 fg-video   same clip, top:15% height:69%, object-fit:cover, object-position per shot, muted
2 inserts    meme images / PNG props / joke-grade colour layers
3 markers    red circles, arrows, name tags (keyframed x/y)
4 stickers   emoji + fake-dialogue text
5 captions   word-by-word from TTS timestamps
6 watermark
audio        vo.wav (0 s) · music (vol ≈ .45, ducked under VO) · sfx
```
```css
.cap{position:absolute;top:52%;width:100%;text-align:center;font:800 48px Poppins;color:#fff;
     -webkit-text-stroke:3px #000;paint-order:stroke fill;text-shadow:0 2px 4px #0009}
.ring{position:absolute;border:12px solid #E00000;border-radius:50%}
.dlg{font:800 42px Poppins;color:#FFE135;-webkit-text-stroke:3px #000;paint-order:stroke fill}
.tag{background:#000;color:#fff;font:500 52px Arial;padding:4px 14px}
```
Timing rule: write times as `frame / 30` rounded down, so frame 83 is `2.766666`.

---

## 3. Storytelling defaults

**Core formula: Deadpan Ironic Reframe (`story.theme`).** Real match moments (fouls, misses, cards, clashes, feuds, sideline arguments, questionable calls, celebrations) are narrated **completely sincerely** in a deadpan voiceover that roasts the moment without breaking character. The roast is implied, never stated.

### Theme / Angle Library (`story.theme`)
| Theme | Focus | Examples |
|---|---|---|
| `kind-act` *(default)* | Ironic "acts of kindness" | Fouls, misses, hair pulls, or balls kicked into the stands framed as generous gestures |
| `controversy` | Clashes & feuds in the funniest deadpan way | Player-vs-player clashes, country/club rivalries, player-vs-coach/manager feuds |
| `dictator` | Star "running the club" | Players (e.g., Mbappé, Messi) "overruling" the manager, calling lineups, tactics, or transfers |
| `referee-boy` / `fifa-boy` | Favouritism by refs or organizations | Controversial calls, soft penalties, spared cards, or VAR rescues framed as special treatment |
| `custom` | Any other football comedy/roast angle | User-specified theme or viral match narrative |

**Per moment, 5 beats (10–13 s, 25–40 words):**
1. **Trigger:** "When/After <STAR> noticed / saw / heard…" or "<STAR> was about to…"
2. **Absurd motive / comedic spin:** a spider on his leg · his dream was to… · he didn't like the manager's tactic · he reminded the referee who the boss is · a little fan wanted the ball · kids from the moon
3. **Visible action:** "so he kindly…", "took it upon himself to…", "immediately overruled…", "without wasting a single second…"
4. **Confirmation:** the real consequence, framed as sincere approval or normal protocol. "The referee was so touched that he gave him a yellow card." / "The coach quietly nodded and accepted his new role."
5. **Tag:** "What a gentleman!" / "What a GOAT." / "What a teammate!" / "The real manager!" / "Totally not rigged!" / "Best friends forever!"

**Video:** Moment 1 is the hook and starts on frame 0 with the most absurd gag. Link moments with "But when…", "A few minutes later…", "Seeing all this kindness, <rival> couldn't let <team> look ungrateful…", or "Meanwhile, the real boss…". End on the tag over a reaction close-up.

**Gag library:** bug/spider rescue · nap helper (😴) · dream fulfilment · gift to fans "watching from heaven" · moon/space (shots over the bar) · referee as supportive dad / personal bodyguard · barber "fresh low taper" (hair pull) · football couple · mercy for the losing team · early celebration · player-as-dictator / real manager · peaceful "friendship talk" (heated clash/feud) · FIFA/VAR VIP membership.

**Vocabulary:** kindly, kind-hearted, gentleman, GOAT, heroic, selfless, generous, so touched, so grateful, took it upon himself, refused to, even the fans supported his decision, politely reminded, totally fair, the real boss.

| Parameter | Default | Range |
|---|---|---|
| `story.theme` | `kind-act` | `kind-act` / `controversy` / `dictator` / `referee-boy` / `fifa-boy` / `custom` |
| `funny.scale` | `3/5` | `1–5` (`1` = funny → `5` = most funny moments) |
| `tone.irony` | deadpan-sincere | deadpan / playful / savage |
| `tone.roastLevel` | 3/5 | 1–5 (higher adds rival-club jabs, e.g. "…happiness Man United never could") |
| `lang.level` | grade 6, past tense, 3rd person | grade 4–9 |
| `moments.count` | 3 | 3 (min) – 5 (max): drives storyboard, words, length |
| `tag.frequency` | end + 0–2 mid | end only / every moment |
| `callbacks` | on ("After helping X achieve his dream…") | on/off |
| `facts.densityPerMoment` | 1 real fact (names, match, real outcome) | 0–2 |

### Funny Scale (`funny.scale`, 1–5)
- **1 — Funny:** Light deadpan chuckle; gentle ironic framing of a minor slip, miss, or reaction.
- **2 — Playfully Funny:** Clear comedic exaggeration and cheeky motive twists.
- **3 — Very Funny (default):** Sharp viral gag, strong absurd motive, and punchy contrast between action and deadpan VO.
- **4 — Hilariously Absurd:** High-absurdity escalating comedy, stacked fake dialogue, and bold comedic callbacks.
- **5 — Most Funny:** Peak chaotic, unhinged moments—maximum comedic escalation, outrageous deadpan spin, and unforgettable punchline/reaction payoff.

**Guardrails:** no real serious injuries, deaths or tragedies; no race, religion, nationality, body or sexuality jokes; no innuendo beyond light 'couple' banter; kids in the crowd stay wholesome; both on-pitch and off-pitch actions of players, coaches/managers, and fans are fair game (no off-pitch guardrail). Spell names right and check the TTS pronunciation (the references say "Lameen" and "Holland", so don't copy that).

### AI TTS voice
| Setting | Default | Range |
|---|---|---|
| Voice | young male, neutral American, warm storyteller (not a sportscaster) | any |
| Rate | about 200 wpm (refs 175–226) | 170–220 |
| Sentence pause | 0.15–0.4 s | 0–0.6 s |
| Emotion | sincere, slightly amazed, **never sarcastic in delivery** | neutral → excited |
| Stability / style | 0.45 / 0.35 | 0.3–0.7 / 0–0.6 |
| Output | WAV 48 kHz + word timestamps | — |

### Script template (about 30 s)
```
[M1 HOOK] When <STAR> noticed <ABSURD TRIGGER>, he kindly <REAL ACTION>.
          <OTHER> was so <touched/grateful> that <REAL CONSEQUENCE>.
[M2]      But when <STAR> saw <TRIGGER 2>, he refused to <NORMAL ACTION> and <REAL ACTION 2> instead.
          Even the <fans/referee> supported his decision.
[M3]      And when <TRIGGER 3>, <STAR> took kindness to another level by <REAL ACTION 3>.
[TAG]     What a <gentleman / GOAT / teammate>!
```
Title: `<Star | Club A x Club B> <Kind | Controversy | Dictator | Referee Boy | FIFA Boy | Respect> Moments 🤍<emoji>`, under 45 characters. Hashtags: #football #soccer #shorts #<player> #<club>.

---

## 4. Script → edit handoff table
| Line | Clip in–out | Layout | Ambient | Visual cues | Insert | Dialogue (bg) |
|---|---|---|---|---|---|---|
| M1-L1 "…kids from the moon…" | clip02 00:01.9–00:03.4 | blur-band | cool-night | red arrow → sky | moon.png | — |
| M1-L3 "…opposition began celebrating" | clip02 00:09.0–00:12.6 | blur-band | none | red circle tracked, 😍 above group | — | — |
| M2-L4 "…get ready for the party" | clip05 00:21.0–00:23.5 | full-bleed | warm-wholesome | — | — | "thank u daddy" magenta (capsule) |

---

## 5. Quality checklist
- [ ] VO starts on frame 0, and the first shot shows a recognisable star
- [ ] Every stressed noun has a visual on its word (circle, tag, insert or close-up)
- [ ] No black bars: wides use the blur-band
- [ ] Captions are 1–2 words, at y about 52%, clear of the YouTube UI (bottom 20%, right rail)
- [ ] Names are spelled and pronounced correctly; real outcomes are accurate
- [ ] Guardrails respected
- [ ] Mix is about -13 LUFS, the music bed has no gaps, match audio is muted
- [ ] The tag line lands on a reaction close-up, and the video ends about 0.5 s later (loops cleanly)

---

## 6. House-style overrides (from the user's review, 2026-11-13). These replace the defaults above.
| Area | New default |
|---|---|
| Title bar | The top 15% (0–288 px) is a **solid bar** (`titleBg`, default #000) showing the video title in bold with emoji: line 1 Poppins 800, 92 px, #FFE135; line 2 Poppins 800, 76 px, white. Footage never shows in this band: blur-band fg starts at 288, and **full-bleed is framed into 1080×1632 below the bar** |
| Fake dialogue | Yellow #FFE135 / magenta #E040FB at **80 px** (1.6× the old 50), 7 px black stroke |
| Emoji | **1.4×** the old sizes (≈ 168–196 px) |
| Arrows | **Only when they explain something you can't otherwise see** (e.g. "over the bar"). Never for decoration, and never pointing at a person who is already obvious |
| Name tags | Placed **just above the player's head** and **tracked** (keyframes every ~0.7 s, linear) |
| Country / club names | A **flag or club logo** sits beside the name in captions and dialogue, at text height (0.72 em), and never wraps away from the name |
| Third-party branding | **Blur "FIFA" text** (boards, broadcast bugs, sleeve badges) in every scene, as tracked blur boxes in the footage plates |

---

## 7. Thumbnails (Stage 9)
| Parameter | Default | Options / notes |
|---|---|---|
| `thumb.count` | 3 | Each one from a different moment |
| `thumb.concepts` | emotional peak · then & now split · the joke as an image | e.g. the Messi–Yamal hug · 2007 bath photo vs 2026 hug · Messi with a halo holding a gift box |
| `thumb.size` | 1080×1920 (9:16) | Shorts custom thumbnails are uploaded in YouTube Studio on desktop |
| `thumb.model` | Google Flow `nano2` | Photoreal; frames from `02_clips\` as reference images (profiles and pacing per the Flow rulebook `google-flow/google-flow-accounts.md`; primary = first enabled profile in `~/.gflow/profiles.json`); text-only prompts on any profile |
| Image prompt | "photoreal sports photography", real kits and numbers, faces sharp, saturated, high contrast, dark or soft top for the title | Always "One single continuous photograph, no collage, no panels" and "No text, no logos, no advertising boards, no watermark" |
| Title line | Poppins 900, 190–210 px, yellow #FFE14D, black stroke, name in caps + 🐐 or the hook | In y 120–700 |
| Second line | White, 100–120 px, ≤ 4 words + 1–2 emoji | — |
| Dialogue sticker | Magenta #FF4FD8, ≈ 96 px, rotated −6°, a line from the video | Never over faces |
| Labels | Black capsule (`pill`) for years and similar | — |
| Safe area | Keep the bottom ~250 px and the right edge clear (Shorts UI) | No title bar on thumbnails |
| Build | `scripts/build_thumbs.py <06_thumbnails> --out <05_render>` reads `thumbs.json` | Headless Chrome render, so the emoji match the video |

Text is never generated by the AI image (it comes out garbled); it is always added in the house style afterwards. The players' faces are AI likenesses, so note this in `publish.md`.
