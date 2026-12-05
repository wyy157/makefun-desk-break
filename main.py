"""Writes one text to /output/entry.txt: a seven-day desk-break
plan for office workers. One routine per day, five minutes or
less, no equipment. Safety first — slow moves, stop if it hurts
— then specific stretches, eye rest, posture and breathing, so
a beginner can follow it cold.
"""

import os

TEXT = """7-Day Desk-Break Plan — 5 minutes a day, no equipment.
Mon: Neck — slow chin tucks x10, ear-to-shoulder hold 20s each side, shoulder rolls x10.
Tue: Eyes — 20-20-20: every 20 min look 20 feet away 20s; finish with slow blinks x10.
Wed: Back — seated spinal twist 30s each side, chest opener clasp hands behind back 20s.
Thu: Wrists — prayer stretch 15s, reverse prayer 15s, fist open-close x10.
Fri: Hips — seated figure-four 30s each side, ankle circles x10.
Sat: Posture — wall angels x8, stand tall 30s, walk 2 min.
Sun: Breathe — box breathing 4-4-4-4 x4 rounds, shoulders down, jaw unclenched.
Stop any move that hurts; keep it slow."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
