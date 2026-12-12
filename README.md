# soccerfunnymots-video

A Claude Code skill that produces a 9:16 football Short in the SoccerFunnyMots deadpan-roasting style. Real match moments are narrated completely sincerely—covering ironic "acts of kindness", player/country/club/coach controversies & feuds, "dictator" players (e.g., Mbappé, Messi), "referee boy / FIFA boy" favouritism gags, and more. It covers ideas to the rendered MP4:

- **Ideas:** 10 ideas, each with 3–5 *web-verified* real moments.
- **Storyboard and clip list** with search terms for every clip you need to find.
- **Watch and lock:** contact sheets of your clips, exact in/out points, and a VO script rewritten so every claim matches the footage.
- **VO processing** (`scripts/process_vo.py`): pause tightening, speed fit, loudness, word timestamps and a mismatch report.
- **Edit** in **HyperFrames**: cuts on VO clauses, word captions, music and SFX, a −13 LUFS mix.
- **Thumbnails** from **Google Flow** stills, with account failover, plus house-style text (`scripts/build_thumbs.py`) and a `publish.md`.

Every stage that needs your call is a gate: Claude stops and waits.

> Independent fan-made tooling. Not affiliated with any channel, club, league or player. Match footage belongs to its rights holders: you find and use clips yourself, and you're responsible for fair use and platform rules.

## Workflow

The stages, gates and rules are in [SKILL.md](SKILL.md). The full style spec (edit, story, captions, audio, thumbnails, every tunable parameter) is [references/style.md](references/style.md).

## Install

```powershell
git clone https://github.com/pastoral/soccerfunnymots-video "$env:USERPROFILE\.claude\skills\soccerfunnymots-video"
```

Or clone it anywhere and link it into `~/.claude/skills/soccerfunnymots-video`. Then, in Claude Code: "give me 10 SoccerFunnyMots ideas about Messi".

## Requirements

- [Claude Code](https://claude.com/claude-code)
- [HyperFrames](https://www.npmjs.com/package/hyperframes) (`npx hyperframes`), Node 20+, ffmpeg, Google Chrome (thumbnail text)
- Python 3.11+ with `faster-whisper`, `numpy` and `Pillow`
- An ElevenLabs account for the voice-over
- The `google-flow` MCP server (gflow CLI) for thumbnails, signed in with at least one profile: `gflow auth login --profile <name>`

## Setup

1. **Your Flow profiles (private).** Copy `google-flow/profiles.example.json` to `~/.gflow/profiles.json` and list your gflow profiles and project ids. **The first enabled profile is your primary account**; the rest are the failover chain, in order. Set `$GFLOW_PROFILES` to use another path. This file stays on your PC and is never committed.
2. **Where videos go.** Set the `VIDEO_WORK_ROOT` environment variable to your video work folder. Each video gets its own folder, named after its project title, directly inside `%VIDEO_WORK_ROOT%`. If it isn't set, the skill asks you.

## What's inside

| Path | What it is |
|---|---|
| `SKILL.md` | Stages 0–9 with gates and rules |
| `references/` | Style spec, idea/storyboard/clip-list/VO templates, HyperFrames build notes, VO processing, thumbnails |
| `scripts/` | `analyze_clips.py` (contact sheets), `process_vo.py` (VO clean-up + timings), `build_thumbs.py` (thumbnail text) |
| `google-flow/` | Flow rulebook (primary account, failover, pacing, "unusual activity" rule), batch runner, example manifest and profiles file |

## License

MIT, see [LICENSE](LICENSE).
