# Shortcron

Ask Claude Code or Codex for a faceless short. Get a finished vertical MP4: a script, a voice, a drawing in every scene and word-by-word captions. It is made on your computer and never posted for you.

![demo](assets/demo.gif)

[Watch the demo with sound (MP4)](assets/demo.mp4)

**Paid tool:** it needs a key. [Start the 7-day free trial](https://shortcron.com/#pricing) (card needed, no charge for 7 days), then $9.90 a month, or $29 once.

## Install in Claude Code
Paste this line in Claude Code:

```
/plugin install shortcron --marketplace Noxxider/shortcron
```

When it asks for your key, paste it from your Shortcron email (you can also do that later, in the chat). Then type:

> Make me a 20-second faceless short about why houseplants die, for busy renters.
>
> Use the Shortcron tools. Show me the script first and wait for my OK.
> If Shortcron is not connected, stop and tell me to get it at https://shortcron.com.

If something is missing, Claude tells you the one next step. The MP4 appears in `./shorts/<title>/`.

Older Claude Code (before 2.1.275): `/plugin marketplace add Noxxider/shortcron`, then `/plugin install shortcron@shortcron`.

The tools need [uv](https://docs.astral.sh/uv/) and ffmpeg. To install both on Windows: `winget install astral-sh.uv Gyan.FFmpeg`, then open a new terminal.

## Install in Codex
1. `winget install astral-sh.uv Gyan.FFmpeg`, then open a new terminal.
2. Download the zip from your Shortcron email, unzip it, and in that folder run `uv tool install ./shortcron-0.1.2-py3-none-any.whl`
3. `shortcron activate <your key>`
4. `codex mcp add shortcron -- shortcron`, and add `codex/AGENTS.md.snippet` to your `AGENTS.md`.

## What you get
- `make_short`: a voice, a picture in every scene (drawn by your agent, or your own), word-by-word captions, a 1080x1920 MP4 with no watermark.
- 17 templates (tips, facts, story and more), and several shorts from one prompt.
- `queue_post`: a posting plan in plain words ("tomorrow 6pm"). Nothing is uploaded.

## Honest limits
- Posting is a local plan only.
- Pictures are simple flat drawings, not footage. Your own pictures work too, or stock photos with a free Pexels key.
- Tested on Windows. Mac and Linux are not tested yet.
- The included voice is 150,000 characters, about 180 shorts: every month on Monthly, once in total with the $29 pack.

## What is in this repo, and what it runs
The free, open parts (MIT): the skill, the plugin files and the Codex examples. The video tools are a separate paid package.
- **Install:** the plugin runs `launch.py` with uv. The first time, it downloads one file from app.shortcron.com with your key and checks it against the SHA-256 written in `launch.py`. The packages it needs come from PyPI, at the exact versions and hashes in `requirements.txt`. Everything goes into the plugin's own data folder.
- **Sent online:** your key (download, voice, renewal) and the spoken words of your script, to app.shortcron.com, which makes the voice with Microsoft Azure. The video itself is made on your computer. [Privacy](https://shortcron.com/privacy)
- **Saved:** your key in `~/.shortcron`, your videos in `./shorts/`. No hooks, and nothing is posted. The tools send no usage data.

Questions: hello@shortcron.com
