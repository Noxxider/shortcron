# Shortcron quickstart (one page)

Ask Claude Code or Codex for a faceless short. Get a captioned 9:16 MP4 and a posting plan. It never posts for you.

**You need:** Python 3.11+, ffmpeg on your PATH, Claude Code or Codex, Windows (tested; Mac/Linux not tested yet).

1. **Get a key.** Free 7-day trial (a card is needed; nothing is charged until day 8) at shortcron.com. Then $9.90 a month, or $29 once for the Starter pack. The email has the package link and your key.
2. **Install:** `uv tool install <package link from the email>`
3. **Connect:** Claude Code: `claude mcp add shortcron -s project -- shortcron`. Codex: `codex mcp add shortcron -- shortcron`.
4. **Add the free skill:** copy `skills/faceless-shorts` from the demo repo into `.claude/skills/` (Codex: see `codex/`).
5. **Activate:** `shortcron activate <your key>`
6. **Ask:** "Make me a 30-second faceless short about why houseplants keep dying, for busy renters."

The MP4 appears in `./shorts/<title>/`. Ask for "tomorrow 6pm" and it saves a plan to a local file. Nothing is uploaded.

**Tips:** one idea per short; hook in the first line; ask for 10 shorts at once to use batch mode; watch every video before you post it.
**Honest limits:** posting is a local plan only; scenes are words only by default (add your own pictures, or stock photos with a free Pexels key); the voice is included with your licence; only the script text goes online, for the voice.
Questions: hello@shortcron.com
