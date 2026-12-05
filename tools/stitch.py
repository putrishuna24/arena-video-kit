#!/usr/bin/env python3
"""Video chaining helpers for the Arena Video Kit. Requires ffmpeg/ffprobe.

Usage:
  stitch.py lastframe <clip.mp4> <out.jpg>     Extract a clip's last frame
                                               (start frame of the next clip).
  stitch.py join <clip1> <clip2> [...] -o <out.mp4>
                                               Concatenate clips, upscale
                                               small ones to the largest
                                               clip's size, loudnorm audio.
  stitch.py mux <video.mp4> <vo.mp3> -o <out.mp4>
                                               Replace the video's audio with
                                               an external voice-over file
                                               (Mode B), loudnorm applied.
"""
import json
import subprocess
import sys


def run(cmd):
    print("+", " ".join(cmd))
    subprocess.run(cmd, check=True)


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json",
         "-show_streams", "-show_format", path],
        capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def lastframe(clip, out):
    dur = float(probe(clip)["format"]["duration"])
    run(["ffmpeg", "-y", "-ss", f"{max(dur - 0.1, 0):.2f}", "-i", clip,
         "-frames:v", "1", "-q:v", "2", out])


def join(clips, out):
    sizes = []
    for c in clips:
        for s in probe(c)["streams"]:
            if s["codec_type"] == "video":
                sizes.append((s["width"], s["height"]))
                break
    tw, th = max(sizes)
    filters, ins = [], []
    for i, c in enumerate(clips):
        ins += ["-i", c]
        filters.append(
            f"[{i}:v]scale={tw}:{th}:force_original_aspect_ratio=decrease,"
            f"pad={tw}:{th}:(ow-iw)/2:(oh-ih)/2,fps=30,setsar=1[v{i}]")
        filters.append(f"[{i}:a]aresample=48000[a{i}]")
    concat_in = "".join(f"[v{i}][a{i}]" for i in range(len(clips)))
    fc = (";".join(filters) + f";{concat_in}concat=n={len(clips)}:v=1:a=1"
          "[v][a]")
    run(["ffmpeg", "-y", *ins, "-filter_complex", fc, "-map", "[v]",
         "-map", "[a]", "-af", "loudnorm=I=-15:TP=-1.5",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", out])


def mux(video, vo, out):
    run(["ffmpeg", "-y", "-i", video, "-i", vo, "-map", "0:v", "-map", "1:a",
         "-af", "loudnorm=I=-15:TP=-1.5", "-c:v", "copy", "-c:a", "aac",
         "-shortest", out])


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 1
    cmd, rest = args[0], args[1:]
    if cmd == "lastframe":
        lastframe(rest[0], rest[1])
    elif cmd == "join":
        out = rest[rest.index("-o") + 1]
        join([a for a in rest if a != "-o" and a != out], out)
    elif cmd == "mux":
        out = rest[rest.index("-o") + 1]
        mux(rest[0], rest[1], out)
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
