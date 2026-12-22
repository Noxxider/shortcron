---
name: faceless-shorts
description: Make faceless vertical short videos (TikTok, Instagram Reels, YouTube Shorts) with the shortcron MCP tools. Use when the user asks for a short, reel, TikTok, vertical video or a batch of them, from a topic, a blog post, docs, a changelog or notes, or wants shorts planned for posting.
---

# Faceless shorts

Tools (MCP server `shortcron`): `script_short`, `make_short`, `queue_post`.

## Flow
1. **Script.** Either write it yourself from the material you have (best when the user gave a file, repo,
   changelog or notes: you know the content), or call `script_short(topic, audience, tone, language)`.
   A script is `{title, scenes:[{say, show}], caption, hashtags}`:
   - 4-7 scenes, 55-95 spoken words in total (about 20-40 s).
   - Scene 1 is the hook: a surprising claim, question or stakes, under 12 words. No greetings.
   - `say` = narration, at most 22 words, plain spoken language. `show` = on-screen headline, at most 5 words,
     not a copy of `say`. Plain words (grade 6-7), no emoji.
   - Last scene: payoff or a short call to follow.
   - No invented statistics, quotes or studies. Facts only if you are sure.
2. **Render.** `make_short(script, style="plain"|"dark", voice=...)`. Takes 40-80 s. The look is plain on purpose:
   a flat page, big plain headline, the user's own picture in a scene when there is one, captions with the spoken word in one accent colour;
   no underlines, counters, emoji, gradients or glows. Images: pass `background_images` (the user's own photos or
   app screenshots: best), or `art="stock"` (Pexels, needs `PEXELS_API_KEY`); `art="auto"` (default) uses stock
   when the key is set and text-only scenes otherwise; `art="generate"` draws flat illustrations (about $0.04). Voices: `en-US-AndrewNeural`
   (default, male), `en-US-AvaNeural` (female), `en-GB-RyanNeural`, `fr-CA-AntoineNeural`, `es-MX-DaliaNeural`.
   Optional `background_images` (local paths) and `music` (local audio file).
   **Leave `output_dir` unset** unless the user names a folder: videos then land in `./shorts/` in the user's
   project, where they expect them. Never point it at a scratch or temp folder.
3. **Report** the MP4 path, its length, the caption and the pictures exactly as the result's `images` field says. Do not open or play the file unless asked.
4. **Schedule only when asked.** `queue_post(video, caption, platforms, when, hashtags)` writes a posting plan.
   It never publishes; say so. Pass the user's own words for `when` ("tomorrow 6pm", "friday 9am"): the server
   resolves them in its local time and returns the exact time. Don't compute dates yourself; call
   `server_time()` if you need today's date.

## Templates (10 ready formats)
`list_templates()` returns them: tips, facts, story, myth (myth vs fact), howto, mistakes, versus (this vs that), explain,
history, checklist. `script_short(topic, template=<name>)` writes in that format. The result has `suggested` {style, voice}:
pass both to `make_short`. When the user has no format in mind, call `list_templates`, offer 3-4 that fit their topic, and
let them pick. Use a template when the user names one or asks for a starter. The MCP prompt `pick_template` runs this
whole flow; `quick_tips`, `surprising_facts` and `short_story` are shortcuts for three of them.

## Licence
If a tool answers that the trial has ended or the key has a problem, tell the user that message as it is. When the user
gives you a key (it starts with "SC1."), call `activate_license(key)`. Make_short adds a `license` line during the trial: mention it once.

## Batches
For "make N shorts about X", write N different angles first (list them to the user in one line each),
then script and render them one at a time.
