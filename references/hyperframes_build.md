# HyperFrames build (Stage 7)

Load `/hyperframes` (plus `/hyperframes-core`, and `/media-use` for music and SFX) and follow its contract. This file holds only the style-specific parts.

## Root
`data-width=1080 data-height=1920 data-fps=30`. Duration = VO length + 0.5 s tail. Times are `frame/30`, rounded down.

## Tracks (one element type per track)
| Track | Content |
|---|---|
| 0 bg-video | blur-band scenes only: same clip, `object-fit:cover; transform:scale(2.5); filter:blur(14px) brightness(.85) saturate(1.25)` |
| 1 fg-video | blur-band: `top:15%; height:69%; width:100%; object-fit:cover; object-position:<x>% 50%`. full-bleed: `inset:0; object-fit:cover`. Grade: `filter:saturate(1.25) contrast(1.1) brightness(1.03)` |
| 2 ambient | full-frame div `background:<hex>; mix-blend-mode:soft-light; opacity:<fg%>`, plus a band-only div at `<bg%>` for blur-band scenes |
| 3 inserts | meme images, PNG props, joke-grade layers (night: `brightness(.35) hue-rotate(160deg)` on fg) |
| 4 markers | red ring, arrow, name tag; x/y keyframed every 3–5 frames to follow the subject |
| 5 stickers | emoji and fake dialogue |
| 6 captions | from `vo_words.json` |
| 7 watermark | channel handle |
| audio | `vo_final.wav` at 0, music bed (about -7 dB under VO, never silent), SFX. All `<video>` elements are muted |

## CSS
```css
.cap{position:absolute;top:52%;left:0;width:100%;text-align:center;font:800 48px Poppins;color:#fff;
     -webkit-text-stroke:3px #000;paint-order:stroke fill;text-shadow:0 2px 4px #0009}
.dlg{position:absolute;font:800 42px Poppins;-webkit-text-stroke:3px #000;paint-order:stroke fill}
.dlg.y{color:#FFE135} .dlg.m{color:#E040FB}
.capsule{background:rgba(0,0,0,.25);border-radius:999px;padding:6px 22px;-webkit-text-stroke:1.5px #000;display:inline-block}
.ring{position:absolute;border:12px solid #E00000;border-radius:50%}
.tag{position:absolute;background:#000;color:#fff;font:500 52px Arial;padding:4px 14px}
.tag::after{content:"";position:absolute;left:50%;top:100%;transform:translateX(-50%);
     border:16px solid transparent;border-top-color:#22DD44}
.wm{position:absolute;top:71%;width:100%;text-align:center;font:500 22px Poppins;color:#fff;opacity:.45}
```

## Motion
- Captions, rings, arrows, tags and inserts switch on and off hard on their word.
- Emoji: GSAP `scale 0→1.15→1`, 5 frames, `back.out(1.7)`.
- Punch-in: hard cut to `scale(1.5)`, or an 8-frame `expo.out` push.
- Slow-mo: `playbackRate=.5` on the key contact. The source must cover twice the duration.
- Moment change: hard cut. One optional 12-frame colour flash (green or white, additive) per video, used at M3→M4 when moments.count=5.

## Music and SFX
Use `/media-use` to find free or royalty-free music matching `music.mood` (default: wholesome, soft piano or music box). Ask before any paid or credit use. SFX are sparse (0–3): a whoosh on the flash and a pop on emoji.

## Render and check
`npx hyperframes check`, then `npx hyperframes render -o ../05_render/<slug>.mp4` (or cloud render). Afterwards check the loudness with `ffmpeg -i out.mp4 -af ebur128 -f null -`. The target is about -13 LUFS.
