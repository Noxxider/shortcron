---
name: faceless-shorts
description: Make faceless vertical short videos (TikTok, Instagram Reels, YouTube Shorts) with the shortcron MCP tools. Use when the user asks for a short, reel, TikTok, vertical video or a batch of them, from a topic, a blog post, docs, a changelog or notes, or wants shorts planned for posting.
---

# Faceless shorts

Tools (MCP server `shortcron`): `script_short`, `make_short`, `queue_post`.

**No `make_short` in your tools?** The server may still be starting: wait 15 seconds and look again. If you see Shortcron's `setup` tool,
call it and pass on its one next step. If neither is there, `uv` is missing: ask the user if you may run `winget install astral-sh.uv Gyan.FFmpeg`
(Mac: `brew install uv ffmpeg`; Linux: `sudo apt install ffmpeg pipx`, then `pipx install uv` and `pipx ensurepath`), then ask them to open a new terminal and restart Claude Code. Never send the user to read a guide.

## Flow
1. **Script.** Either write it yourself from the material you have (best when the user gave a file, repo,
   changelog or notes: you know the content), or call `script_short(topic, audience, tone, language)`.
   A script is `{title, style, voice, caption, hashtags, scenes:[{say, show, drawing}]}`:
   - 4-7 scenes. The voice says about 3.4 words a second: 20 s = 70 words, 25 s = 85, 30 s = 100. Count the words before you
     render; most scripts come out too short. No length asked: 70-95 words. Asked to keep it short: 45-60 words, 3 scenes.
   - Scene 1 is the hook: a surprising claim, question or stakes, under 12 words. No greetings.
   - `say` = narration, at most 22 words, plain spoken language. `show` = on-screen headline, at most 5 words,
     not a copy of `say`. Plain words (grade 6-7), no emoji.
   - Last scene: payoff or a short call to follow.
   - **Hook check (before you render).** Write 3 hook options for scene 1, each under 12 words and a different angle:
     a question, a surprising claim, and stakes (what they lose). Show them as a numbered list with your pick marked
     ("I would use 2, because ..."), then wait for the user's choice. If the user said "just make it", asked for a
     batch, or you cannot ask (headless run), use your pick and say which hook you used in the report. This is
     plain writing in the same chat: no extra tool call and no extra cost.
   - No invented statistics, quotes or studies. Facts only if you are sure.
2. **Draw a picture for every scene.** You draw it, as SVG, in the scene's `drawing` field. It needs no key and costs
   nothing extra. See "Drawing" below. If the user has a photo or app screenshot that fits a scene, put its path in that
   scene's `image` instead.
   Set `style` ("plain" = white page, "dark") and `voice` in the script too.
3. **Render.** `make_short(script)`, with no other setting unless the user asked for one. Takes 40-80 s. The look is plain on purpose:
   a flat page, big plain headline, one picture per scene, captions with the spoken word in one accent colour;
   no underlines, counters, emoji, gradients or glows. Voices: `en-US-AndrewNeural`
   (default, male), `en-US-AvaNeural` (female), `en-GB-RyanNeural`, `fr-CA-AntoineNeural`, `es-MX-DaliaNeural`.
   Optional `background_images` (local paths) and `music` ("ambient" = bundled soft loop, or a local audio file) and `captions` ("pop" default, "bold", "karaoke", "boxed", "minimal").
   **Leave `output_dir` unset** unless the user names a folder: videos then land in `./shorts/` in the user's
   project, where they expect them. Never point it at a scratch or temp folder.
4. **Look once.** Open the `stills` image from the result: it shows every scene side by side. Fix a drawing only when a stranger
   could not name the object, a part floats loose or covers another, or an animal has the wrong number of arms or legs (count them: four on a dog, also from the side). Also fix
   any drawing that `images` says was not used, and add or cut words when the video is more than 5 seconds off the length the user
   asked for. Then render once more, with all fixes together. Never more than two renders.
5. **Report** the MP4 path, its length, the caption and the pictures exactly as the result's `images` field says. Do not open or play the video unless asked.
6. **Schedule only when asked.** `queue_post(video, caption, platforms, when, hashtags)` writes a posting plan.
   It never publishes; say so. Pass the user's own words for `when` ("tomorrow 6pm", "friday 9am"): the server
   resolves them in its local time and returns the exact time. Don't compute dates yourself; call
   `server_time()` if you need today's date.

## Drawing
The rules are in the `drawing` field of `make_short` (canvas, colours for each page, what to leave out). How to get it right:
- **Single quotes inside the SVG** (`fill='#c8102e'`), as in the example: shorter, and nothing to escape.
- **Pick the object first.** Ask: with the sound off, what one thing shows this scene? Draw a pan, a plant, a phone, a
  bed, an animal. For an idea, draw what it does to an object (rust on the pan, a phone face down, a wilted leaf). For
  "breathe slowly" draw a sleeping face or a chest under a blanket, not rings.
- **One accent.** Everything is ink and greys; the accent goes on the one thing the scene is about.
- **Build it from the back to the front:** big body shape, then 2-4 parts, then the one detail that says what it is (bristles
  on a brush, a hole in a handle, stripes on a towel). Without that detail a cloth looks like a spatula.
- **Keep a series.** Define the main object once and use the same shape, size and colours in every scene; change what happens to it.
- **Check the numbers before you send it.** Do the parts touch where they should? Is the drop right under the bottle? Do shapes with a
  `rotate` still end inside 0-1000 and 0-830?

Example, scene "Scrub it warm" on the plain page (a pan from above, a brush in the accent):
```svg
<svg viewBox='0 0 1000 830'>
<rect x='620' y='436' width='340' height='68' rx='34' fill='#1d1a1a'/><circle cx='930' cy='470' r='14' fill='#fff'/>
<circle cx='340' cy='470' r='310' fill='#1d1a1a'/><circle cx='340' cy='470' r='250' fill='#3a3636'/>
<g transform='translate(400 440) rotate(-38)'><rect x='-170' y='40' width='340' height='90' fill='#d9d9d9'/>
<path d='M-130 40v90M-80 40v90M-30 40v90M20 40v90M70 40v90M120 40v90' stroke='#8a8a8a' stroke-width='14'/>
<rect x='-190' y='-40' width='380' height='90' rx='40' fill='#c8102e'/><rect x='150' y='-28' width='360' height='66' rx='33' fill='#c8102e'/></g>
</svg>
```

## Templates (17 ready formats)
`list_templates()` returns them: tips, facts, story, myth (myth vs fact), howto, mistakes, versus (this vs that), explain,
history, checklist, quiz, beforeafter, onetrick, pov, ranking (top 3), unpopular, whyit. `script_short(topic, template=<name>)` writes in that format. The result has `suggested` {style, voice}:
set both in the script, and draw in that style's colours. When the user has no format in mind, call `list_templates`, offer 3-4 that fit their topic, and
let them pick. Use a template when the user names one or asks for a starter. The MCP prompt `pick_template` runs this
whole flow; `quick_tips`, `surprising_facts` and `short_story` are shortcuts for three of them.

## Licence
**What goes online, if the user asks:** the spoken words and the key, to app.shortcron.com, for the voice (Microsoft Azure makes it, we do not store the text). Shortcron sends no usage data. `settings` has the full list.

If a tool answers that the trial has ended or the key has a problem, tell the user that message as it is. When the user
gives you a key (it starts with "SC1."), call `activate_license(key)`. Make_short adds a `license` line during the trial: mention it once.

## Batches
For "make N shorts about X", write N different angles first (list them to the user in one line each), then script, draw
and render them one at a time: one `make_short` call per short, each with its own drawings. Don't use `make_batch` for this:
it writes the scripts itself, so its shorts have no drawings.
