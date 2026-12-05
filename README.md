# Arena Video Kit — Episodic 10-Second Clips with Consistent Character + Voice

This repository is a production playbook for an AI agent (Arena) that generates
short episodic videos. Read this whole file before generating anything, then
follow it exactly for every episode. The owner sends you this repo link plus an
episode brief (see `episode-template.md`). Your job: produce the episode's
clips so they connect seamlessly with the previous ones — same character, same
voice, same world.

## Output spec (never change)

- Clip length: ~10 seconds each. One clip = one scene beat.
- Aspect ratio: 9:16 vertical. If image-to-video, the start frame itself must
  be 9:16 or the output will not be.
- Video model: minimax-h3-max (when selectable).
- Language: ALL narration and dialogue in Bahasa Indonesia, written out
  verbatim in the generation prompt. English prompt text produces English
  audio — never let that happen.
- No text, captions, logos, or watermarks rendered inside the video unless the
  episode brief explicitly asks for them.

## Character consistency (the three locks)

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
  similar across clips, NOT identical. Acceptable for one-off clips.
- **Mode B — external voice file (exact).** Generate the visuals with NO
  narration (ambient sound only). The owner supplies one voice-over audio
  file recorded/generated with a single fixed voice. Mux it over the joined
  clips with `tools/stitch.py mux`. This is the only mode where the voice is
  guaranteed identical every episode. Default to Mode B for any series that
  runs longer than 2 episodes.

## Workflow per episode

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
  silent/ambient.
- Never rename or redesign the character mid-series.
- A rejected generation still counts against the daily quota — when a
  generation is refused or errors, report it and stop instead of resending
  variations in a loop.
- Keep every prompt in Bahasa Indonesia, including scene directions.
