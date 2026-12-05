# Arena Video Kit — Consistent-Character Videos, Short Clips and Long Single Takes

This repository is a production playbook for an AI agent (Arena) that generates
videos. Read this whole file before generating anything, then follow it exactly.
The owner sends you this repo link plus ONE brief/paste. Your job: produce the
video the paste asks for — same character throughout, dialogue exactly as
written, no improvisation.

There are two production modes. The paste tells you which one applies:

- **Long Mode** (default for full episodes): ONE video of 30-60 seconds in a
  single generation. See the Long Mode section below.
- **Clip-Chain Mode**: a series of ~10-second clips chained by frames. Use it
  when the paste asks for separate clips, or as the fallback when a long
  generation breaks (see Film Mode).

## Output spec (never change)

- Aspect ratio: 9:16 vertical for episodes and Shorts. (Films in Clip-Chain
  Film Mode are the exception: landscape 16:9.) If image-to-video, the start
  frame itself must match the target ratio or the output will not.
- Video model: minimax-h3-max (when selectable).
- Language: ALL narration and dialogue in Bahasa Indonesia, written out
  verbatim in the generation prompt. English prompt text produces English
  audio — never let that happen.
- No text, captions, logos, or watermarks rendered inside the video unless the
  brief explicitly asks for them. Papers, bills, and documents on screen are
  drawn as plain scribble lines, never readable letters.

## Long Mode — one 30-60 second video in a single generation

Proven on 2026-12-05: the generated duration follows the scope of the script
you are given. A single-clip request produces ~10 seconds. A complete episode
script in one paste produced 15-second and 30-second videos. This mode exists
so a full episode costs ONE generation and has no chain drift.

Rules:

1. **Agent chat mode only.** Never use the template menu (animated short,
   product ad, cinematic shot, etc.) and never paste the script into the
   direct video-generation box on arena.ai/video. Both ignore this playbook:
   templates return standard short clips of 10-13 seconds, and the direct
   video box is a blind comparison arena — one prompt produces TWO videos
   from two anonymous models (10s landscape and 15s vertical in the
   2026-12-05 test), the model selector is disabled there, minimax-h3-max
   is not guaranteed, and the whole script gets crammed into 10-15 seconds
   of garbled narration. The long generations (15s, 30s) only ever came
   from the agent route, where the agent itself drives the generation.
2. **The paste is the whole job.** It contains the full script: every scene
   beat in order and every spoken line in quotes. Generate exactly that.
   Never invent extra narration, never drop a line, never reorder scenes.
3. **Paste budget: 2,500 characters maximum** (the prompt box limit). If a
   brief you receive is longer, compress the staging directions first —
   never the dialogue lines.
4. **State the total duration in words** ("satu video utuh sekitar 1 menit"),
   never as per-scene timestamps. Timestamp splits (0-10s, 10-20s) are
   ignored by the model; list the scenes as an untimed sequence instead.
5. **Dialogue starts in the first second.** No silent opening B-roll:
   a generation that opens with 8 silent seconds runs out of room and cuts
   the last line off mid-word (observed failure, 2026-12-05). Every written
   line must finish before its scene changes.
6. **Cast: 2-3 characters in dialogue** beats one solo narrator. Characters
   speak on camera to each other, not as an off-screen voice-over.
7. **One character design, whole video.** Either use the verbatim character
   block from `characters.md`, or — when the paste says to create the
   character yourself — invent ONE original design and keep that exact same
   face, hair, and outfit in every scene. Never swap the design mid-video
   (observed failure: a 30-second generation changed the lead from a yellow
   hoodie to a blue bomber jacket halfway through).
8. **Return** the finished video file plus a one-sentence description of
   each character you created, so the owner can lock them as canon.

If a long generation still breaks (design swap, cut-off dialogue), report it
and fall back to Clip-Chain Mode for that episode instead of resending
variations in a loop.

## Verified Arena facts (official docs + live tests, 2026-12-05)

Source: help.arena.ai, "How to Generate Videos with Video Arena", plus two
live test runs on 2026-12-05.

- Video Arena is **Battle mode only**: every prompt generates two videos
  from two anonymous models. There is no Direct or Side-by-Side mode for
  video, so no specific model (e.g. minimax-h3-max) can be selected.
- Docs: "Generated videos are typically 5-8 seconds long." Observed range
  in tests: 10-15 seconds. No documented route to a longer single video.
- **Limit: 2 generations per 24-hour period per account** (docs, and
  observed: after the 2nd generation the send button reads "Daily usage
  limit reached" with a reset countdown). An Edit submission also counts
  as a full generation.
- The **Edit button is not an extender**: it attaches the video as a
  reference file above the prompt box, and submitting is a fresh Battle
  generation — 2 new videos, quota charged. In the test the character
  design carried over, but the two results flipped orientation randomly
  (one vertical, one landscape) and the narration recycled the original
  script's lines instead of speaking only the new instruction.
- Consequence: long episodes come from the agent chat route steering the
  duration (observed 15s and 30s), or from chaining short generations and
  joining them locally with `tools/stitch.py` — never from one direct
  video-box generation.

## Character consistency in Clip-Chain Mode (the three locks)

1. **Verbatim character block.** Every generation prompt must contain the
   episode's character block copied EXACTLY from `characters.md` — same words,
   same order, never paraphrased, never shortened. If the owner corrects the
   character, update `characters.md` and the reference image together.
2. **Full start frame.** The first frame of every clip must show the
   character's FACE + OUTFIT + LOCATION together. Never start from a close-up
   of a hand, a doorknob, or a body part: the model only anchors the first
   second from a tight frame and invents a new character and place when the
   shot widens.
3. **Frame chaining.** Clip N+1 starts from the LAST FRAME of clip N. Extract
   it with `tools/stitch.py lastframe` and use it as the start frame. This is
   what makes separate 10-second generations play as one continuous film.

## Voice consistency (pick one mode per series, never mix)

- **Mode A — generated voice (approximate).** Paste the narration text
  verbatim into every prompt, plus the series' voice block from
  `characters.md` (age, gender, tone, pace) copied exactly. The voice will be
  similar across clips, NOT identical. Acceptable for one-off clips and for
  all Long Mode episodes.
- **Mode B — external voice file (exact).** Generate the visuals with NO
  narration (ambient sound only). The owner supplies one voice-over audio
  file recorded/generated with a single fixed voice. Mux it over the joined
  clips with `tools/stitch.py mux`. This is the only mode where the voice is
  guaranteed identical every episode. Default to Mode B for any series that
  runs longer than 2 episodes.

## Film Mode — one 1-minute film from chained clips (fallback)

Use this when the brief says FILM, or when Long Mode failed for the episode.
A film is 6 clips x 10 seconds joined into ONE video of ~60 seconds.
**Format: landscape 16:9.** Films are regular videos, NOT Shorts — never
make a film vertical. (Single short episodes are the opposite: 9:16.)

**Voice rule (owner's decision): the voice is Arena's own generated voice,
the same in every clip.** Arena has no voice-lock setting — the voice is
sampled fresh by the video model on every generation. The only way to keep
it the same is discipline, all three together:
1. The series VOICE BLOCK from `characters.md` copied **verbatim** into
   every clip prompt, word for word. Never paraphrase it.
2. All clips of a film generated **back-to-back in the same session**,
   never spread across chats.
3. The character speaks **on camera** (dialogue), not as an off-screen
   narrator — a visible speaker anchors the generated voice.
Even then the result is *very close*, never guaranteed identical. If a
finished film's voice drifts audibly, that clip is regenerated, not patched.

Workflow:
1. **Script first.** The brief contains the full narration/dialogue for the
   whole 60 seconds plus a per-clip beat table, already split per clip
   (~22-25 words per 10s clip). Do not start generating before the script
   is complete.
2. **Generate the 6 clips back-to-back in this same session**, each prompt
   carrying: the character block verbatim, the voice block verbatim, that
   clip's dialogue lines in quotes, and the start frame = previous clip's
   last frame (`tools/stitch.py lastframe`).
3. **Track progress.** After each finished clip, append one line to
   `progress.md` in the workspace (clip number, file name, last-frame file).
   If the session dies or the daily quota (2 generations) runs out, the
   next session reads `progress.md`, re-reads this playbook, and resumes
   from the last finished clip — never restart from clip 1.
4. **Join** all 6 clips: `tools/stitch.py join ... -o film-final.mp4`
   (keep the generated audio — it IS the film's voice).
5. Verify: total duration ~60s, every clip's character matches the block,
   the voice sounds like one person across all 6 clips. Deliver
   `film-final.mp4` plus the film's last frame.

Quota reality: 6 clips = 6 generations = 3 days on one account. That is
expected; the progress file is what makes a multi-day film possible.

Fallback if the owner ever wants a *guaranteed identical* voice instead:
render one external VO with `tools/voice.py` and mux it over silent clips
(Mode B). Not the default — the default is Arena's own voice, above.

## Workflow per episode (Clip-Chain Mode, single clips / short series)

1. Read the episode brief. Note: character block, narration text (verbatim),
   the 3 visual beats, and the start frame (last frame of the previous clip,
   or the character reference image for episode 1).
2. Generate clip by clip. After each clip, extract its last frame
   (`tools/stitch.py lastframe`) and use it as the next clip's start frame.
3. Check every clip before accepting it: duration ~10s, 9:16, face and outfit
   match the character block, location matches, no drift. A clip that drifts
   is rejected and regenerated — do not "fix it in the edit".
4. Join the episode's clips and normalize audio:
   `tools/stitch.py join clip1.mp4 clip2.mp4 -o episode.mp4`
   Arena audio often sits near -24 dB (too quiet); the join step normalizes
   it. In Mode B, mux the owner's VO after joining.
5. Deliver the finished episode file plus the last frame (it is the next
   episode's start frame).

## Hard rules

- Never invent narration. If the brief has no narration text, the clip is
  silent/ambient. In Long Mode, the paste's quoted lines are the ONLY words
  spoken.
- Never rename or redesign a character mid-video or mid-series.
- A rejected generation still counts against the daily quota — when a
  generation is refused or errors, report it and stop instead of resending
  variations in a loop.
- Keep every prompt in Bahasa Indonesia, including scene directions.
- One paste from the owner is one job. Do not split a Long Mode episode into
  multiple clips, and do not merge separate clip briefs into one video.
