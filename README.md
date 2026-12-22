# Shortcron

Ask Claude Code or Codex for a faceless short. Get a captioned 9:16 MP4 and a posting plan. It runs on your computer and never posts for you.

![demo](assets/demo.gif)

[Watch the 13 s demo (MP4)](assets/demo.mp4)

## What you get
- `script_short`: Claude writes a 20-34 s script (or you give one).
- `make_short`: voice, one scene per line (words, or your own pictures), word-by-word captions, 1080x1920 MP4 (about a minute on a normal PC).
- `queue_post`: a schedule in plain words ("tomorrow 6pm") written to a local plan. Nothing is uploaded.
- 10 starter templates (tips, facts, story and more) and batch mode.

## Install in about 2 minutes
You need Python 3.11+, ffmpeg on your PATH, and Claude Code or Codex.
1. Get a free 7-day trial or buy a key at [shortcron.com](https://shortcron.com) (Starter pack $29 once, or $9.90 a month). The welcome email has the package link and your key.
2. `uv tool install <package link from the email>`
3. `claude mcp add shortcron -s project -- shortcron` (Codex: `codex mcp add shortcron -- shortcron`)
4. Copy `skills/faceless-shorts` from this repo into your project's `.claude/skills/`. For Codex, use `codex/config.toml.example` and `codex/AGENTS.md.snippet`.
5. `shortcron activate <your key>`

## Make your first short (30 seconds)
In Claude Code, type:
> Make me a 30-second faceless short about why houseplants keep dying, for busy renters.

The MP4 appears in `./shorts/<title>/`.

## Honest limits
- Posting is a local plan only.
- Scenes are words only by default. Add your own pictures, or stock photos with a free Pexels key.
- Tested on Windows. Mac and Linux are not tested yet.
- Voice: included with your licence (Azure Speech, no account needed). You can use your own Azure key instead.

## What is in this repo
Only the free, open parts: the agent skill (`skills/faceless-shorts/SKILL.md`), MCP config examples (`.mcp.json`, `codex/`) and the demo. The Shortcron server (script, voice, captions, render, scheduling) is a separate paid package and is **not** in this repo. The skill and config files are MIT licensed (`LICENSE`).

Questions: hello@shortcron.com.
