#!/usr/bin/env python3
"""Locked-3 Formula — Best AI Video Formula for Animation.

Entry for make.fun bounty u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.
Writes the formula text to /output/entry.txt (993 chars, within the 1-1000 gate).
The formula: prompt template + workflow + tool chain + exact settings, with
character, sound and quality each locked, applied scene by scene to the Milo
story, and a carry-over rule from scene to scene.
"""

import os

# Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 chars, not
# whitespace-only. This text is 993 chars / 995 bytes, verified by running
# main.py and measuring the output file.
ENTRY = """LOCKED-3 FORMULA
TEMPLATE: "[STYLE] 3D, [CHARACTER], [ACTION], [SETTING], [LIGHT], [CAMERA], 24fps, 9:16, seed 42, --no morph, blur, limbs"
WORKFLOW: 1 Sheet: Milo front/side/close-up + hex palette. 2 Hero still: Midjourney v6, seed 42, --ar 9:16 --style raw. 3 Video per scene: Runway Gen-4, 5s, camera locked. 4 Voice: ElevenLabs, one voice ID per character. 5 Mix: DaVinci Resolve, -14 LUFS.
CHARACTER LOCK: same sheet, seed 42, hero still as first-frame ref every scene; never retype Milo — paste sheet.
SOUND LOCK: rain loop -20dB, piano 60bpm C-major, Milo meow = same voice ID every scene, music -6dB under dialogue.
QUALITY LOCK: 720x1280, Pixar-style 3D, warm light, motion brush 0.3, 24fps, Topaz to 1080x1920.
MILO SCENES: S1 walk in rain, lantern unlit, piano low. S2 lantern lights gold, rain turns to sparkles, meow. S3 share light under one umbrella, friends join, score swells.
CARRY-OVER: end each scene on the next first frame; re-check sheet, seed, voice before each render."""

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
