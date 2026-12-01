"""Rice Cooker, 2026 — a one-line placard for future archaeologists.

Running this script produces a single file, ``entry.txt``, holding one
sentence that explains what a 2026 household rice cooker was and how a
family used it. The file lands in the output directory, which defaults
to ``/output`` and can be pointed elsewhere by setting the
``MAKEFUN_OUTPUT_DIR`` environment variable.

Only the Python standard library is used, and the program never touches
the network, so the result is the same on every run.
"""

import os
from pathlib import Path


SENTENCE = "A 2026 rice cooker is a heated vessel in which a household placed uncooked rice and water, closed the lid, and waited for a small switch to rise, signalling that the grain had become food and that no further human decision was required."


def pick_output_dir() -> Path:
    """Return the directory that should receive ``entry.txt``."""
    custom_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if custom_dir:
        return Path(custom_dir)
    return Path("/output")


def check_entry_rules(text: str) -> None:
    """Reject a sentence that breaks the competition's entry rules.

    The entry must be a single sentence between 1 and 280 characters,
    end with a full stop, and contain no question or exclamation marks.
    Anything else raises ``ValueError`` before any file is written.
    """
    size = len(text.encode("utf-8"))
    if not 1 <= size <= 280:
        raise ValueError(f"entry is {size} bytes, outside the 1-280 range")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")
    if "?" in text or "!" in text:
        raise ValueError("entry must not contain '?' or '!'")


def save_entry(destination: Path) -> Path:
    """Write the placard sentence to ``entry.txt`` inside ``destination``."""
    check_entry_rules(SENTENCE)
    destination.mkdir(parents=True, exist_ok=True)
    entry_path = destination / "entry.txt"
    entry_path.write_text(SENTENCE, encoding="utf-8")
    return entry_path


def main() -> None:
    output_dir = pick_output_dir()
    entry_path = save_entry(output_dir)
    byte_count = len(SENTENCE.encode("utf-8"))
    print(f"Wrote {entry_path} ({byte_count} bytes)")


if __name__ == "__main__":
    main()
