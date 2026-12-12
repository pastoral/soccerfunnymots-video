---
name: soccerfunnymots-video
description: Produce a SoccerFunnyMots-style football Short (real match clips narrated with deadpan roasting VO—covering ironic "kindness" moments, player/country/club/coach controversies & feuds, "dictator" players like Mbappé/Messi, "referee boy / FIFA boy" favouritism gags, and more) from idea to rendered 9:16 MP4. Use when the user asks for football/soccer funny Shorts ideas ("give me 10 video ideas"), a SoccerFunnyMots storyboard, clip list/search terms, processing their ElevenLabs VO, editing their football clips in this style with HyperFrames, or making thumbnails for a SoccerFunnyMots video (Google Flow).
---

# SoccerFunnyMots video production

**Style source of truth:** `references/style.md`. It covers the edit and story defaults and every tunable parameter.
Human-readable copies (docx and md), if you keep them, live in
`%VIDEO_WORK_ROOT%\`.
Read `references/style.md` before Stage 2 and again before Stage 7.

**Roles:** Claude writes ideas, storyboards and clip lists, processes the VO, edits, and makes thumbnails. The user picks the idea, finds and downloads the clips, and generates the VO in ElevenLabs.

## Video folder
Each video gets its own folder directly inside `%VIDEO_WORK_ROOT%`, named after the project title the user gave (for example `%VIDEO_WORK_ROOT%\Kind moments of El Clasico\`; keep the user's wording, only replace characters Windows forbids in folder names). Never add `Football`, `SoccerFunnyMoto`, `videos` or date levels above it. Use a `-2` suffix if the name is already taken. The folder has these subfolders. `VIDEO_WORK_ROOT` is an environment variable holding the user's video work folder; if it is unset, ask the user where their videos live before creating anything.
```
00_ideas.md
01_storyboard\  storyboard_draft.md  clip_list.md  storyboard_final.md  vo_script.txt
02_clips\       M1_*.mp4  M2_*.mp4 …            (user drops clips here)
03_vo\          vo_raw.*  (user)  →  vo_final.wav  vo_words.json  vo_report.md
04_project\     HyperFrames project
05_render\      <slug>.mp4  publish.md (title, description, hashtags, thumbnails)  thumb_*.png
06_thumbnails\  ref\ (frames)  raw\ (Flow images)  thumbs.json  thumb_*.png
```
When the user starts from Stage 0 with no idea chosen yet, write `00_ideas.md` into `%VIDEO_WORK_ROOT%\_ideas\<date>-<topic>.md`. Create the video folder once an idea is picked.

## Stages and gates
Gates are marked **[GATE]**. At each one, stop, show the output, and wait for the user's go-ahead or edits. Never move past a gate on your own.

| # | Stage | Do |
|---|---|---|
| 0 | **Ideas** | Take the user's topic (player, club, match, theme) or pick trending ones yourself. Produce **10 ideas** using `references/ideas_template.md`. Each idea needs a title, an angle and 3–5 candidate *real* moments. **Web-verify every moment** with WebSearch: the match, the date, roughly the minute, and that footage is likely online. Drop moments you can't verify. **[GATE]** The user picks one. |
| 1 | **Parameters** | Confirm `story.theme` (`kind-act`, `controversy`, `dictator`, `referee-boy` / `fifa-boy`, or custom), `funny.scale` (1–5, default 3; 1 = funny → 5 = most funny moments), `moments.count` (3–5, default 3), and any overrides: layout per moment, ambient colour, dialogue/caption capsule, roast level, music mood. Use the defaults from style.md for anything not given. |
| 2 | **Draft storyboard + clip list** | Fill `references/storyboard_template.md` with one block per moment. Then fill `references/clip_list_template.md` with the search info for every clip needed. **[GATE]** |
| 3 | User finds clips | Wait. The user drops files into `02_clips\` named `M<n>_<anything>.mp4`. |
| 4 | **Watch and lock** | Run `python -I scripts/analyze_clips.py <02_clips> <work>`, then Read the contact sheets and the frames around each action. For each moment, find the exact in/out of the action and the reaction shot. Rewrite the VO so every claim matches something visible and each moment's words fit its footage at about 200 wpm (about 3.3 words/s). Flag clips that are missing, too short, low-res or the wrong action, and ask for replacements. Write `storyboard_final.md` and `vo_script.txt` (`references/vo_script_template.md`). **[GATE]** |
| 5 | User makes VO | Wait for `03_vo\vo_raw.*` from ElevenLabs. The voice spec is in style.md §3. |
| 6 | **VO processing** | Run `python -I scripts/process_vo.py <vo_raw> <03_vo> --script <vo_script.txt> --target <seconds>`. It tightens pauses to ≤0.35 s, fits the speed (1.0–1.15x, pitch kept), normalises, and writes word timestamps plus a mismatch report. If names are mispronounced or words don't match, ask the user to regenerate those lines. Details are in `references/vo_processing.md`. |
| 7 | **Edit** | Load `/hyperframes` and follow `references/hyperframes_build.md` and style.md. Source free music and SFX via `/media-use`, and ask before anything paid. Cut on VO clause boundaries using `vo_words.json`, with captions from the same file. Mix at -13 LUFS, with music about 7 dB under the VO and clip audio muted. |
| 8 | **Review + render** | `npx hyperframes check`, then render 1080x1920 at 30 fps into `05_render\`. Spot-check frames at every moment start and confirm the loudness. Write `publish.md` with the title formula, description and 3–5 hashtags. **[GATE]** One revision round, then re-render. |
| 9 | **Thumbnails** | Follow `references/thumbnails.md`. Pick 3 concepts from different moments (emotional peak, then & now, the joke as an image). Generate them in Google Flow (`nano2`, 9:16) without asking first. Accounts, failover and pacing follow the Flow rulebook `google-flow/google-flow-accounts.md`: the **first enabled profile in the private `~/.gflow/profiles.json` is the primary account**, and the rest are the failover chain. For more than 3 images use the background runner `google-flow/run_batch.py` in `06_thumbnails\`. Add the house-style text with `python -I scripts/build_thumbs.py <06_thumbnails> --out <05_render>`, then show all 3. **[GATE]** The user picks one. Add the Thumbnails section to `publish.md`. |

## Rules
- Every narrated action or gag (kind act, controversy, dictator move, referee favour, etc.) must be visible in the footage. Never invent who did what; only the *motive* or comedic spin is invented.
- Guardrails from style.md: no real serious injuries or tragedies, no race, religion, nationality, body or sexuality jokes, kids stay wholesome; off-pitch actions of players, coaches/managers, and fans have no guardrails and are fair game.
- Spell names correctly on screen. In `vo_script.txt`, add phonetic hints where TTS is likely to stumble (Lamine → "La-meen Ya-mal", Kubarsí → "Koo-bar-SEE").
- Parameter overrides use the `name=value` syntax from style.md, at any stage.
- Clips are third-party broadcast footage. Remind the user once per video about fair-use or transformative use and channel risk; don't lecture.
- Scripts need `faster-whisper`, `numpy` and `ffmpeg`. Run Python with `-I`. Never run code from the clips folder.
