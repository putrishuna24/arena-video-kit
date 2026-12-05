#!/usr/bin/env python3
"""Single-pass voice-over renderer for the Arena Video Kit (Film Mode).

Renders the WHOLE film narration in one TTS pass, so the voice is identical
across the entire video by construction. Uses edge-tts (free, needs
internet):  pip install edge-tts

Indonesian voices:
  id-ID-GadisNeural  (female)
  id-ID-ArdiNeural   (male)

Usage:
  voice.py <script.txt> <out.mp3> [--voice id-ID-GadisNeural]
                                  [--fit 60] [--rate +0%]
--fit N: after rendering, measure the duration and, if it differs from N
seconds by more than 3%, time-fit it with ffmpeg atempo (pitch preserved).
"""
import subprocess
import sys


def duration(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", path], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def main():
    args = sys.argv[1:]
    if len(args) < 2:
        print(__doc__)
        return 1
    script, out = args[0], args[1]
    voice = "id-ID-GadisNeural"
    rate = "+0%"
    fit = None
    i = 2
    while i < len(args):
        if args[i] == "--voice":
            voice = args[i + 1]; i += 2
        elif args[i] == "--rate":
            rate = args[i + 1]; i += 2
        elif args[i] == "--fit":
            fit = float(args[i + 1]); i += 2
        else:
            i += 1
    subprocess.run(["edge-tts", "--voice", voice, "--rate", rate,
                    "--file", script, "--write-media", out], check=True)
    dur = duration(out)
    print(f"rendered {out}: {dur:.1f}s, voice {voice}")
    if fit and abs(dur - fit) / fit > 0.03:
        factor = dur / fit
        tmp = out + ".fit.mp3"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", out,
                        "-af", f"atempo={factor:.4f}", tmp], check=True)
        subprocess.run(["mv", tmp, out], check=True)
        print(f"time-fitted to {duration(out):.1f}s (atempo {factor:.3f})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
