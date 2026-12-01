"""Sell ice to a penguin in one line.

Writes the single pitch line to /output/entry.txt. The program is
deterministic and model-free: the same line is produced on every run.
"""

from pathlib import Path

# The pitch: a penguin already wears the tuxedo, so sell him the one
# thing a proposal still needs - a diamond. The ice pebble doubles as
# a risk-free closer, because a refusal melts away with the evidence.
PITCH = (
    "Sir, you already own the tuxedo - you're just missing the diamond: "
    "this flawless ice pebble wins her heart tonight, and if she says "
    "no, it melts. No evidence, no awkward waddle home."
)

MAX_CHARS = 199


def build_pitch() -> str:
    """Return the pitch after checking it fits the competition gate."""
    pitch = PITCH.strip()
    if not 1 <= len(pitch) <= MAX_CHARS:
        raise ValueError(f"pitch must be 1-{MAX_CHARS} characters")
    if "\n" in pitch:
        raise ValueError("pitch must be a single line")
    return pitch


def main() -> None:
    pitch = build_pitch()
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(pitch + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
