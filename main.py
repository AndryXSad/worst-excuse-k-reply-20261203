"""The Worst Excuse for Replying k to a Three-Paragraph Message — make.fun entry.

Writes a single line, the funniest excuse for replying "k" to a
three-paragraph message, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). Standard library only,
deterministic: the same line every run.

Design (see DESIGN.md): the narrator read all three heartfelt
paragraphs in the shower, tried to answer with wet hands, and the
phone heroically registered a single dripping "k" — a concrete scene,
a vivid image, and the punchline lands on the last words. The premise
is one the field is unlikely to use (no dead battery, autocorrect,
pet on the keyboard, or alarm).
"""

import os

ENTRY = "I read all three paragraphs in the shower, tried to reply with wet hands, and my phone heroically registered a single dripping k."


def main() -> None:
    # Guard the gate before writing: one line, 1-280 chars, not blank.
    # A bad line must fail loudly here, never ship as an invalid entry.
    line = ENTRY.strip()
    # Determinism self-check: the shipped line is exactly the designed entry.
    assert line == ENTRY, "entry line drifted from the designed entry"
    if not line or "\n" in line or len(line) > 280:
        raise ValueError("entry line fails the gate: must be one line, 1-280 chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
