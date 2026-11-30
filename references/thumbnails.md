# Thumbnails (Stage 9)

Make **3 options**, each built on a different moment of the video, then the user picks one.
Output: `06_thumbnails\` (raw Flow images, `thumbs.json`, the PNGs), with the PNGs copied to `05_render\`.

## 1. Pick 3 concepts
Grab frames from the render for a quick look (`ffmpeg -ss <t> -i 05_render\<file>.mp4 -frames:v 1 -vf scale=360:-1`), hstack them into one sheet, and Read it.
Choose 3 different angles, for example:
| Type | Example (Messi video) | Why it works |
|---|---|---|
| **Emotional peak**: the best real moment, shot close | A: Messi hugging Yamal after the final | Faces plus emotion. The user chose this one |
| **Then & now / split**: two pictures that tell the story | B: 2007 bath photo above the 2026 hug | Curiosity gap |
| **The joke as an image**: the ironic "kindness" made literal | C: Messi with a halo holding out a gift box, the penalty going wide behind him | Shows the channel's humour |

## 2. Generate the images in Google Flow
- **Accounts, `profile=`/`project=` per call, failover, pacing and the "unusual activity" rule follow the Flow rulebook** `google-flow/google-flow-accounts.md`. Read it first. Profiles come from the private `~/.gflow/profiles.json`: the first enabled one is the primary account, the others are the failover chain in order. Reference-image jobs run only on profiles marked `refs: true`.
- Generate the 3 concepts **without asking first**. The user's choice comes at the **[GATE]** after the text is added.
- Reference images are full-res frames from `02_clips\`, extracted into `06_thumbnails\ref\`. These are the action frame and any photo the user supplied. They lock the kits, the pose and the moment.
- Model `nano2`, aspect `9:16`, `count` 1–2. Usually only 1 file comes back.
- Run the 3 jobs **one after another** (never in parallel), 15–20 s apart, per the rulebook.
- Prompt checklist:
  - "photoreal sports photography", the real kits and numbers, faces sharp and clearly lit, saturated punchy colours, high contrast
  - keep the top of the frame soft or dark for the title: "upper part of the frame as dark soft background"
  - for single scenes, start with "One single continuous photograph, no collage, no panels, no split". Without it, Flow sometimes stacks panels with visible seams
  - end with "No text, no logos, no advertising boards, no watermark". The text is added in step 3 because AI text comes out garbled
- Check every image (Read it). Regenerate when you see seams, extra panels, broken hands or faces, or sponsor logos.
- Copy the images to `06_thumbnails\raw\<X_name>.jpg`. Flow saves them under `Documents\GoogleFlow\images\<date>\`.

## 3. Add the text (house style)
Write `06_thumbnails\thumbs.json` (format in the docstring of `scripts/build_thumbs.py`) and run:
```
python -I <skill>/scripts/build_thumbs.py <video>\06_thumbnails --out <video>\05_render
```
Text rules:
- **Big title line:** yellow `y`, Poppins 900, 190–210 px, with a black stroke. Use the player's name in caps + 🐐 or the hook ("MESSI'S GIFT 🎁").
- **Second line:** white `w`, 100–120 px, at most 4 words + 1–2 emoji ("KINDEST GOAT EVER 🤍😇").
- **Optional dialogue sticker:** magenta `m`, about 96 px, rotated -6°, reusing a line from the video ("“love u Leo”"). Keep it off the faces.
- **Labels** such as years: `pill: true` (black capsule).
- Use `shade: true` when the top of the image is bright.
- Keep the title in y 120–700. The bottom ~250 px and the right edge get covered by the Shorts UI in the feed.
- No title bar on the thumbnail. That bar belongs to the video only.

Render the 3 PNGs, hstack them into one sheet, Read it, fix any text that covers faces, and show the user all 3. **[GATE]** The user picks one.

## 4. publish.md
Add a "Thumbnails" table to `05_render\publish.md` (file, based on, text), mark the chosen one, and add:
- Shorts only take a custom thumbnail through YouTube Studio on desktop. The mobile app only lets you pick a frame.
- The players' faces are AI-generated likenesses.
