# Episode Brief — copy, fill, send with the repo link

## FILM brief (1 minute, 6 clips, one voice)

```
MODE: FILM
FORMAT: landscape 16:9 (regular video, NOT a Short)
TITLE: (...)
CHARACTER: (which block from characters.md)
VOICE: id-ID-GadisNeural (female) / id-ID-ArdiNeural (male)
FULL NARRATION (verbatim, ~130-150 words, Bahasa Indonesia):
"..."
BEATS PER CLIP:
1. (0-10s) ...
2. (10-20s) ...
3. (20-30s) ...
4. (30-40s) ...
5. (40-50s) ...
6. (50-60s) ... (final beat; its last frame is the film's closing frame)
```

## Single-episode brief

```
SERIES: (name, e.g. Sisi Terang style / Raka / Laras)
CHARACTER: (which block from characters.md)
VOICE MODE: A (generated) / B (external VO file attached)
START FRAME: (last frame of previous clip / reference image for episode 1)
NARRATION (verbatim, Bahasa Indonesia):
"..."
BEATS:
1. (opening visual, must show face + outfit + location)
2. (middle action)
3. (closing beat / cliffhanger — its last frame starts the next episode)
```

## Spec lock — paste this block into EVERY generation prompt

The playbook alone is not enough: every new generation is a different worker
who skims the SOP. Repeat these lines inside each prompt, word for word:

```
Format: video vertikal 9:16, durasi 10 detik, tanpa teks di dalam video.
Gaya visual: (paste the style line from the character block, e.g. "kartun 2D
datar berwarna cerah" / "gaya game blok" / "live-action realistis").
Karakter: (paste the character block from characters.md VERBATIM — same
words, same order, never paraphrased).
Frame awal: (attach the start frame image) — wajah, baju, dan lokasi harus
kelihatan sekaligus di frame pertama.
Narasi Bahasa Indonesia, ucapkan persis seperti ini: "..."
```

## Rules reminder

- Never paraphrase the character block. The copy in the prompt must match
  `characters.md` character for character.
- If a generation breaks the spec (wrong style, wrong outfit, wrong ratio),
  reject it and regenerate — do not "fix it in the edit".
- After each accepted clip, extract the last frame with
  `tools/stitch.py lastframe` and attach it to the next clip's prompt.

## Filled example — "Bersin" (educational series, 1 clip)

```
SERIES: Educational explainer
CHARACTER: Pria Kartun (characters.md #1)
VOICE MODE: A
START FRAME: reference image of the character, bright living room
NARRATION (verbatim, Bahasa Indonesia):
"Kenapa mata kita selalu merem saat bersin? Ternyata itu refleks otomatis
tubuh! Tapi uniknya, kita sebenarnya bisa bersin dengan mata terbuka!"
BEATS:
1. Close on his curious face in a bright living room, dust flies toward his
   nose, the itch builds.
2. One hard sneeze, body thrown back, eyes shut tight.
3. He grins at the camera, holds both eyelids open with thumb and index
   finger, inhales dust again, sneezes hard with eyes wide open, then points
   proudly at his own eyes and laughs.
```
