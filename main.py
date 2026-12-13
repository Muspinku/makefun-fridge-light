import os
import sys
from pathlib import Path

ENTRY = (
    "I lit you eating your sister's baby-shower cake at 3 a.m., "
    "whispering 'the baby won't remember'; at breakfast you'll "
    "blame your nephew. He isn't born yet."
)

MIN_LEN = 1
MAX_LEN = 160


def check_shape(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on a single line")
    size = len(text)
    if size < MIN_LEN or size > MAX_LEN:
        raise ValueError(f"entry length {size} outside {MIN_LEN}-{MAX_LEN}")
    return size


ANCHORS = ("baby-shower cake", "breakfast", "nephew", "3 a.m.")
CLOSING = "He isn't born yet."


def check_scene(text):
    lowered = text.lower()
    missing = [phrase for phrase in ANCHORS if phrase not in lowered]
    if missing:
        raise ValueError("scene anchors missing: " + ", ".join(missing))
    words = text.replace(";", " ").replace(",", " ").split()
    if not 18 <= len(words) <= 32:
        raise ValueError(f"word count {len(words)} feels off for one breath")
    if not text.endswith(CLOSING):
        raise ValueError("the last clause must land the unborn-nephew twist")
    if text.count("'") % 2:
        raise ValueError("quoted whisper has an unmatched apostrophe pair")
    blame_at = lowered.index("blame")
    breakfast_at = lowered.index("breakfast")
    if breakfast_at > blame_at:
        raise ValueError("breakfast must arrive before the blame does")
    return len(words)


def destination():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    folder = Path(raw) if raw else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    check_shape(ENTRY)
    check_scene(ENTRY)
    target = destination()
    target.write_text(ENTRY, encoding="utf-8", newline="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
